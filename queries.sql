-- ============================================================
-- E-Commerce Sales & Customer Analytics
-- SQL Queries for Business Insights
-- Author: Diksha Bansal
-- Database: MySQL / PostgreSQL compatible
-- ============================================================

-- ─────────────────────────────────────────────────────────────
-- TABLE STRUCTURE (for reference)
-- ─────────────────────────────────────────────────────────────

/*
customers   : customer_id, customer_name, age, gender, city, segment, join_date
orders      : order_id, customer_id, order_date, order_month, order_year, status, payment_method, total_amount
order_items : order_id, product_id, product_name, category, quantity, unit_price, discount, line_revenue
products    : product_id, name, category, price
*/


-- ─────────────────────────────────────────────────────────────
-- 1. OVERALL BUSINESS KPIs
-- ─────────────────────────────────────────────────────────────
SELECT
    COUNT(DISTINCT o.order_id)                                      AS total_orders,
    COUNT(DISTINCT o.customer_id)                                   AS unique_customers,
    ROUND(SUM(oi.line_revenue), 0)                                  AS total_revenue,
    ROUND(AVG(o.total_amount), 0)                                   AS avg_order_value,
    ROUND(SUM(CASE WHEN o.status = 'Returned'  THEN 1 ELSE 0 END)
          / COUNT(*) * 100, 1)                                      AS return_rate_pct,
    ROUND(SUM(CASE WHEN o.status = 'Cancelled' THEN 1 ELSE 0 END)
          / COUNT(*) * 100, 1)                                      AS cancel_rate_pct
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered';


-- ─────────────────────────────────────────────────────────────
-- 2. MONTHLY REVENUE TREND WITH MoM GROWTH
-- ─────────────────────────────────────────────────────────────
WITH monthly_rev AS (
    SELECT
        o.order_month,
        ROUND(SUM(oi.line_revenue), 0) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'Delivered'
    GROUP BY o.order_month
)
SELECT
    order_month,
    revenue,
    LAG(revenue) OVER (ORDER BY order_month)                           AS prev_month_revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY order_month))
          / LAG(revenue) OVER (ORDER BY order_month) * 100, 1)         AS mom_growth_pct
FROM monthly_rev
ORDER BY order_month;


-- ─────────────────────────────────────────────────────────────
-- 3. CATEGORY-WISE REVENUE ANALYSIS
-- ─────────────────────────────────────────────────────────────
SELECT
    oi.category,
    COUNT(DISTINCT o.order_id)                                         AS total_orders,
    SUM(oi.quantity)                                                   AS units_sold,
    ROUND(SUM(oi.line_revenue), 0)                                     AS revenue,
    ROUND(SUM(oi.line_revenue) / SUM(SUM(oi.line_revenue)) OVER () * 100, 1) AS revenue_share_pct,
    ROUND(AVG(oi.discount) * 100, 1)                                   AS avg_discount_pct
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY oi.category
ORDER BY revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- 4. TOP 10 PRODUCTS BY REVENUE
-- ─────────────────────────────────────────────────────────────
SELECT
    oi.product_id,
    oi.product_name,
    oi.category,
    SUM(oi.quantity)                                                   AS units_sold,
    COUNT(DISTINCT o.order_id)                                         AS order_count,
    ROUND(SUM(oi.line_revenue), 0)                                     AS total_revenue,
    ROUND(AVG(oi.unit_price * (1 - oi.discount)), 0)                  AS avg_selling_price
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY oi.product_id, oi.product_name, oi.category
ORDER BY total_revenue DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- 5. CITY-WISE PERFORMANCE
-- ─────────────────────────────────────────────────────────────
SELECT
    c.city,
    COUNT(DISTINCT c.customer_id)                                      AS total_customers,
    COUNT(DISTINCT o.order_id)                                         AS total_orders,
    ROUND(SUM(oi.line_revenue), 0)                                     AS revenue,
    ROUND(AVG(o.total_amount), 0)                                      AS avg_order_value,
    ROUND(SUM(oi.line_revenue) / SUM(SUM(oi.line_revenue)) OVER () * 100, 1) AS revenue_share_pct
FROM customers c
JOIN orders o        ON c.customer_id = o.customer_id
JOIN order_items oi  ON o.order_id    = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY c.city
ORDER BY revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- 6. PAYMENT METHOD ANALYSIS
-- ─────────────────────────────────────────────────────────────
SELECT
    payment_method,
    COUNT(order_id)                                                    AS total_orders,
    ROUND(SUM(total_amount), 0)                                        AS total_revenue,
    ROUND(AVG(total_amount), 0)                                        AS avg_order_value,
    ROUND(COUNT(order_id) / SUM(COUNT(order_id)) OVER () * 100, 1)    AS order_share_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY payment_method
ORDER BY total_orders DESC;


-- ─────────────────────────────────────────────────────────────
-- 7. RFM SEGMENTATION
-- ─────────────────────────────────────────────────────────────
WITH rfm_base AS (
    SELECT
        o.customer_id,
        DATEDIFF('2025-01-01', MAX(o.order_date))           AS recency,
        COUNT(DISTINCT o.order_id)                           AS frequency,
        ROUND(SUM(o.total_amount), 2)                        AS monetary
    FROM orders o
    WHERE o.status = 'Delivered'
    GROUP BY o.customer_id
),
rfm_scored AS (
    SELECT
        customer_id, recency, frequency, monetary,
        NTILE(4) OVER (ORDER BY recency DESC)      AS r_score,
        NTILE(4) OVER (ORDER BY frequency ASC)     AS f_score,
        NTILE(4) OVER (ORDER BY monetary ASC)      AS m_score
    FROM rfm_base
),
rfm_total AS (
    SELECT *,
        (r_score + f_score + m_score) AS rfm_score
    FROM rfm_scored
)
SELECT
    customer_id, recency, frequency, monetary,
    r_score, f_score, m_score, rfm_score,
    CASE
        WHEN rfm_score >= 10 THEN 'Champions'
        WHEN rfm_score >= 8  THEN 'Loyal Customers'
        WHEN rfm_score >= 6  THEN 'Potential Loyalists'
        WHEN rfm_score >= 4  THEN 'At Risk'
        ELSE 'Lost Customers'
    END AS customer_segment
FROM rfm_total
ORDER BY rfm_score DESC;


-- ─────────────────────────────────────────────────────────────
-- 8. RFM SEGMENT SUMMARY
-- ─────────────────────────────────────────────────────────────
WITH rfm_segmented AS (
    -- (same CTE as query 7 above)
    WITH rfm_base AS (
        SELECT customer_id,
               DATEDIFF('2025-01-01', MAX(order_date)) AS recency,
               COUNT(DISTINCT order_id)                 AS frequency,
               ROUND(SUM(total_amount), 2)              AS monetary
        FROM orders WHERE status = 'Delivered'
        GROUP BY customer_id
    )
    SELECT customer_id,
           CASE
               WHEN (NTILE(4) OVER (ORDER BY recency DESC) +
                     NTILE(4) OVER (ORDER BY frequency)    +
                     NTILE(4) OVER (ORDER BY monetary)) >= 10 THEN 'Champions'
               WHEN (NTILE(4) OVER (ORDER BY recency DESC) +
                     NTILE(4) OVER (ORDER BY frequency)    +
                     NTILE(4) OVER (ORDER BY monetary)) >= 8  THEN 'Loyal Customers'
               WHEN (NTILE(4) OVER (ORDER BY recency DESC) +
                     NTILE(4) OVER (ORDER BY frequency)    +
                     NTILE(4) OVER (ORDER BY monetary)) >= 6  THEN 'Potential Loyalists'
               WHEN (NTILE(4) OVER (ORDER BY recency DESC) +
                     NTILE(4) OVER (ORDER BY frequency)    +
                     NTILE(4) OVER (ORDER BY monetary)) >= 4  THEN 'At Risk'
               ELSE 'Lost Customers'
           END AS segment,
           monetary
    FROM rfm_base
)
SELECT
    segment                           AS customer_segment,
    COUNT(customer_id)                AS customer_count,
    ROUND(AVG(monetary), 0)           AS avg_monetary,
    ROUND(SUM(monetary), 0)           AS total_monetary
FROM rfm_segmented
GROUP BY segment
ORDER BY total_monetary DESC;


-- ─────────────────────────────────────────────────────────────
-- 9. GENDER-WISE PURCHASE BEHAVIOUR
-- ─────────────────────────────────────────────────────────────
SELECT
    c.gender,
    COUNT(DISTINCT c.customer_id)                                     AS customers,
    COUNT(DISTINCT o.order_id)                                        AS orders,
    ROUND(SUM(oi.line_revenue), 0)                                    AS revenue,
    ROUND(AVG(o.total_amount), 0)                                     AS avg_order_value,
    GROUP_CONCAT(DISTINCT oi.category ORDER BY SUM(oi.line_revenue) DESC SEPARATOR ', ') AS top_categories
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id    = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY c.gender;


-- ─────────────────────────────────────────────────────────────
-- 10. CUSTOMER LIFETIME VALUE (CLV) – TOP 20
-- ─────────────────────────────────────────────────────────────
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    c.segment,
    COUNT(DISTINCT o.order_id)          AS total_orders,
    ROUND(SUM(o.total_amount), 0)       AS lifetime_value,
    ROUND(AVG(o.total_amount), 0)       AS avg_order_value,
    MIN(o.order_date)                   AS first_order,
    MAX(o.order_date)                   AS last_order,
    DATEDIFF(MAX(o.order_date),
             MIN(o.order_date))         AS customer_lifespan_days
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'Delivered'
GROUP BY c.customer_id, c.customer_name, c.city, c.segment
ORDER BY lifetime_value DESC
LIMIT 20;


-- ─────────────────────────────────────────────────────────────
-- 11. YEAR-OVER-YEAR COMPARISON
-- ─────────────────────────────────────────────────────────────
SELECT
    order_year,
    COUNT(DISTINCT order_id)            AS total_orders,
    COUNT(DISTINCT customer_id)         AS unique_customers,
    ROUND(SUM(total_amount), 0)         AS total_revenue,
    ROUND(AVG(total_amount), 0)         AS avg_order_value
FROM orders
WHERE status = 'Delivered'
GROUP BY order_year
ORDER BY order_year;


-- ─────────────────────────────────────────────────────────────
-- 12. REPEAT vs NEW CUSTOMERS
-- ─────────────────────────────────────────────────────────────
WITH order_counts AS (
    SELECT customer_id,
           COUNT(DISTINCT order_id) AS order_count
    FROM orders
    WHERE status = 'Delivered'
    GROUP BY customer_id
)
SELECT
    CASE WHEN order_count = 1 THEN 'New (1 order)'
         WHEN order_count <= 3 THEN 'Returning (2–3 orders)'
         ELSE 'Loyal (4+ orders)'
    END                                 AS customer_type,
    COUNT(customer_id)                  AS customer_count,
    ROUND(COUNT(customer_id) / SUM(COUNT(customer_id)) OVER () * 100, 1) AS pct_of_customers
FROM order_counts
GROUP BY customer_type
ORDER BY customer_count DESC;
