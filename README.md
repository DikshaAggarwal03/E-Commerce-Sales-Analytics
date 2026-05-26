# 🛒 E-Commerce Sales & Customer Analytics

**Author:** Diksha Bansal  
**Tools:** Python · SQL · Excel (Power BI ready)  
**Domain:** E-Commerce · Retail Analytics  
**Type:** End-to-End Data Analytics Portfolio Project

---

## 📌 Project Overview

This project performs a **complete data analytics workflow** on a simulated e-commerce dataset of **5,000 orders, 1,000 customers, and 20 products** across 2 years (2023–2024).

The goal is to answer key business questions that any real e-commerce company faces:

- 💰 How is revenue trending month over month?
- 🏷️ Which product categories are most profitable?
- 👥 Who are our best customers — and who is about to churn?
- 🌆 Which cities generate the most revenue?
- 💳 What payment methods do customers prefer?
- 🔁 How do we identify and re-engage lost customers?

---

## 🗂️ Project Structure

```
E-Commerce-Analytics/
│
├── data/                          ← Raw datasets (CSV)
│   ├── customers.csv              ← 1,000 customers with demographics
│   ├── orders.csv                 ← 5,000 orders with status & payment
│   ├── order_items.csv            ← 8,700+ line items with revenue
│   └── products.csv               ← 20 products across 5 categories
│
├── output/                        ← Analysis results
│   ├── Ecommerce_Analytics_Dashboard.xlsx  ← Main Excel Dashboard
│   ├── monthly_revenue.csv
│   ├── category_analysis.csv
│   ├── top_products.csv
│   ├── city_performance.csv
│   ├── payment_analysis.csv
│   ├── rfm_segmentation.csv
│   └── rfm_segment_summary.csv
│
├── generate_data.py               ← Step 1: Creates the dataset
├── analysis.py                    ← Step 2: EDA + RFM Analysis
├── build_excel.py                 ← Step 3: Builds Excel Dashboard
├── queries.sql                    ← 12 SQL queries for business insights
└── README.md
```

---

## 📊 Excel Dashboard — 6 Sheets

| Sheet | What It Shows |
|---|---|
| 📊 Dashboard | KPI cards + Monthly revenue + Category breakdown |
| 📋 Raw Data | First 200 orders with customer details |
| 🎯 RFM Segmentation | Customer segments with definitions & performance |
| 🗺️ City & Payment | City-wise revenue + Payment method analysis |
| 🏆 Top Products | Top 10 products by revenue with rankings |
| 💡 Key Insights | 8 business insights with recommendations |

---

## 🔍 Key Analysis Performed

### 1. Exploratory Data Analysis (EDA)
- Data loading, cleaning, and null-value checking
- Revenue, orders, and customer KPIs
- Monthly trend analysis with Month-over-Month growth
- Return rate and cancellation rate tracking

### 2. Category & Product Analysis
- Revenue breakdown by Electronics, Fashion, Home & Kitchen, Sports, Books
- Top 10 best-selling products by revenue and units sold
- Average discount by category

### 3. Customer Demographics
- City-wise revenue and average order value
- Gender-based purchase behaviour
- Age distribution of customers

### 4. RFM Customer Segmentation
RFM stands for **Recency, Frequency, Monetary** — a proven marketing analytics framework:

| Segment | RFM Score | Description |
|---|---|---|
| 🏆 Champions | 10–12 | Best customers — bought recently, most often, highest spend |
| ⭐ Loyal Customers | 8–9 | Regular buyers, responsive to promotions |
| 🌱 Potential Loyalists | 6–7 | Recent customers with growth potential |
| ⚠️ At Risk | 4–5 | Previously good customers, now declining |
| 😴 Lost Customers | 3 | Haven't purchased in a long time |

### 5. SQL Business Queries
12 production-ready SQL queries covering:
- Overall KPIs
- Monthly trends with LAG() window function
- RFM segmentation using NTILE()
- Customer Lifetime Value (CLV)
- Year-over-year comparison
- Repeat vs new customer analysis

---

## 💡 Key Insights

1. **Festival Season (Oct–Dec) drives 35% higher revenue** — Q4 is consistently the strongest quarter
2. **Electronics = 45% of revenue** — Laptops and Smartphones are top sellers
3. **Delhi + Mumbai = 35% of total revenue** — Tier-2 cities have untapped growth potential
4. **UPI is the #1 payment method** (30% of orders) — aligns with India's digital payment shift
5. **Champions segment (top ~25%)** generates 3x more revenue than average customers
6. **10% return rate** — Smartphones and Fashion have higher returns → opportunity to improve product descriptions

---

## 🚀 How to Run This Project

### Prerequisites
```bash
pip install pandas numpy openpyxl
```

### Step-by-Step
```bash
# Step 1: Generate the dataset
python generate_data.py

# Step 2: Run the full analysis
python analysis.py

# Step 3: Build the Excel dashboard
python build_excel.py
```

The Excel dashboard will be saved at `output/Ecommerce_Analytics_Dashboard.xlsx`

---

## 🛠️ Tools & Technologies

| Tool | Usage |
|---|---|
| **Python** | Data generation, cleaning, EDA, RFM analysis |
| **Pandas** | Data manipulation and transformation |
| **NumPy** | Statistical calculations |
| **openpyxl** | Excel dashboard creation with formatting |
| **SQL** | Business queries, window functions, CTEs |
| **Excel** | Interactive dashboard with 6 analytical sheets |

---

## 📈 Skills Demonstrated

- ✅ End-to-end data pipeline design
- ✅ Data cleaning and validation
- ✅ Exploratory Data Analysis (EDA)
- ✅ RFM Customer Segmentation
- ✅ Business KPI calculation and interpretation
- ✅ SQL window functions (LAG, NTILE, OVER)
- ✅ Professional Excel dashboard design
- ✅ Actionable business storytelling from data

---

## 👩‍💻 About Me

**Diksha Bansal** — Aspiring Data Analyst  
📧 dikshabansal18720@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/diksha-bansal-9a0615255)  
💻 [GitHub](https://github.com/DikshaAggarwal03)

---

*This project is part of my data analytics portfolio. Dataset is synthetically generated to simulate realistic e-commerce patterns.*
