"""
E-Commerce Sales & Customer Analytics
Script 2: Full Analysis (EDA + RFM Segmentation + Insights)
Author: Diksha Bansal
Description: Cleans data, performs EDA, builds RFM model, exports summary to Excel
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings("ignore")

print("=" * 60)
print("  E-COMMERCE SALES & CUSTOMER ANALYTICS")
print("  Author: Diksha Bansal")
print("=" * 60)

# ── 1. LOAD DATA ──────────────────────────────────────────────────────────────
print("\n[1] Loading data...")
customers_df   = pd.read_csv("data/customers.csv")
orders_df      = pd.read_csv("data/orders.csv", parse_dates=["order_date"])
order_items_df = pd.read_csv("data/order_items.csv")
products_df    = pd.read_csv("data/products.csv")

print(f"   Customers  : {len(customers_df):,} rows")
print(f"   Orders     : {len(orders_df):,} rows")
print(f"   Order Items: {len(order_items_df):,} rows")

# ── 2. DATA CLEANING ──────────────────────────────────────────────────────────
print("\n[2] Data Cleaning...")

# Check nulls
for name, df in [("Customers", customers_df), ("Orders", orders_df), ("Order Items", order_items_df)]:
    nulls = df.isnull().sum().sum()
    print(f"   {name}: {nulls} null values")

# Remove cancelled & returned from revenue analysis
revenue_orders = orders_df[orders_df["status"] == "Delivered"].copy()
print(f"   Delivered orders kept for revenue: {len(revenue_orders):,}")

# Merge for full analysis
full_df = order_items_df.merge(orders_df[["order_id","customer_id","order_date","order_month","order_year","status","payment_method","total_amount"]], on="order_id")
full_df = full_df.merge(customers_df[["customer_id","age","gender","city","segment"]], on="customer_id")

print(f"   Merged dataset: {len(full_df):,} rows")

# ── 3. SALES SUMMARY ─────────────────────────────────────────────────────────
print("\n[3] Sales Analysis...")

delivered_df = full_df[full_df["status"] == "Delivered"]

total_revenue  = delivered_df["line_revenue"].sum()
total_orders   = revenue_orders["order_id"].nunique()
total_customers= orders_df["customer_id"].nunique()
avg_order_val  = revenue_orders["total_amount"].mean()
return_rate    = (orders_df["status"] == "Returned").sum() / len(orders_df) * 100

print(f"   Total Revenue     : ₹{total_revenue:,.0f}")
print(f"   Total Orders      : {total_orders:,}")
print(f"   Unique Customers  : {total_customers:,}")
print(f"   Avg Order Value   : ₹{avg_order_val:,.0f}")
print(f"   Return Rate       : {return_rate:.1f}%")

# ── 4. MONTHLY REVENUE TREND ──────────────────────────────────────────────────
monthly = (delivered_df.groupby("order_month")["line_revenue"]
           .sum().reset_index()
           .rename(columns={"line_revenue": "revenue"}))
monthly["order_month"] = pd.to_datetime(monthly["order_month"])
monthly = monthly.sort_values("order_month")
monthly["mom_growth"] = monthly["revenue"].pct_change() * 100
monthly["order_month_str"] = monthly["order_month"].dt.strftime("%b %Y")

# ── 5. CATEGORY ANALYSIS ──────────────────────────────────────────────────────
category = (delivered_df.groupby("category")
            .agg(revenue=("line_revenue","sum"),
                 orders=("order_id","nunique"),
                 units_sold=("quantity","sum"))
            .reset_index()
            .sort_values("revenue", ascending=False))
category["revenue_share"] = (category["revenue"] / category["revenue"].sum() * 100).round(1)

# ── 6. TOP PRODUCTS ───────────────────────────────────────────────────────────
top_products = (delivered_df.groupby(["product_id","product_name","category"])
                .agg(revenue=("line_revenue","sum"),
                     units_sold=("quantity","sum"),
                     orders=("order_id","nunique"))
                .reset_index()
                .sort_values("revenue", ascending=False)
                .head(10))

# ── 7. CITY-WISE PERFORMANCE ──────────────────────────────────────────────────
city_perf = (delivered_df.groupby("city")
             .agg(revenue=("line_revenue","sum"),
                  orders=("order_id","nunique"),
                  customers=("customer_id","nunique"))
             .reset_index()
             .sort_values("revenue", ascending=False))
city_perf["avg_order_value"] = (city_perf["revenue"] / city_perf["orders"]).round(0)

# ── 8. PAYMENT METHOD ANALYSIS ────────────────────────────────────────────────
payment = (orders_df[orders_df["status"]=="Delivered"]
           .groupby("payment_method")
           .agg(orders=("order_id","count"),
                revenue=("total_amount","sum"))
           .reset_index()
           .sort_values("orders", ascending=False))
payment["order_share"] = (payment["orders"] / payment["orders"].sum() * 100).round(1)

# ── 9. RFM SEGMENTATION ───────────────────────────────────────────────────────
print("\n[4] RFM Segmentation...")

snapshot_date = orders_df["order_date"].max() + pd.Timedelta(days=1)

rfm = (orders_df[orders_df["status"]=="Delivered"]
       .groupby("customer_id")
       .agg(
           last_order=("order_date", "max"),
           frequency=("order_id", "nunique"),
           monetary=("total_amount", "sum")
       ).reset_index())

rfm["recency"] = (snapshot_date - rfm["last_order"]).dt.days

# Score 1-4 (4 = best)
rfm["R_score"] = pd.qcut(rfm["recency"],   q=4, labels=[4,3,2,1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["frequency"].rank(method="first"), q=4, labels=[1,2,3,4]).astype(int)
rfm["M_score"] = pd.qcut(rfm["monetary"].rank(method="first"),  q=4, labels=[1,2,3,4]).astype(int)
rfm["RFM_score"]= rfm["R_score"] + rfm["F_score"] + rfm["M_score"]

def segment_customer(score):
    if score >= 10: return "Champions"
    elif score >= 8: return "Loyal Customers"
    elif score >= 6: return "Potential Loyalists"
    elif score >= 4: return "At Risk"
    else: return "Lost Customers"

rfm["customer_segment"] = rfm["RFM_score"].apply(segment_customer)
rfm["monetary"] = rfm["monetary"].round(2)
rfm["recency"]  = rfm["recency"].astype(int)

seg_summary = (rfm.groupby("customer_segment")
               .agg(customer_count=("customer_id","count"),
                    avg_recency=("recency","mean"),
                    avg_frequency=("frequency","mean"),
                    avg_monetary=("monetary","mean"))
               .reset_index())
seg_summary = seg_summary.round(1)

print(f"   RFM Segments:")
for _, row in seg_summary.iterrows():
    print(f"   {row['customer_segment']:<22}: {int(row['customer_count'])} customers | Avg ₹{row['avg_monetary']:,.0f}")

# ── 10. GENDER ANALYSIS ───────────────────────────────────────────────────────
gender = (delivered_df.groupby("gender")
          .agg(revenue=("line_revenue","sum"),
               orders=("order_id","nunique"),
               customers=("customer_id","nunique"))
          .reset_index())

# ── 11. EXPORT SUMMARY STATS (for Excel dashboard) ───────────────────────────
print("\n[5] Saving analysis results...")

summary_stats = pd.DataFrame({
    "Metric": ["Total Revenue (₹)", "Total Orders", "Unique Customers", "Avg Order Value (₹)", "Return Rate (%)", "Total Products"],
    "Value":  [f"₹{total_revenue:,.0f}", f"{total_orders:,}", f"{total_customers:,}", f"₹{avg_order_val:,.0f}", f"{return_rate:.1f}%", "20"]
})

# Save all outputs
monthly_out = monthly[["order_month_str","revenue","mom_growth"]].rename(columns={"order_month_str":"Month"})
monthly_out["revenue"] = monthly_out["revenue"].round(0)
monthly_out["mom_growth"] = monthly_out["mom_growth"].round(1)

rfm_out = rfm[["customer_id","recency","frequency","monetary","R_score","F_score","M_score","RFM_score","customer_segment"]]

# Write to CSVs for Excel import
summary_stats.to_csv("output/summary_stats.csv", index=False)
monthly_out.to_csv("output/monthly_revenue.csv", index=False)
category.to_csv("output/category_analysis.csv", index=False)
top_products.to_csv("output/top_products.csv", index=False)
city_perf.to_csv("output/city_performance.csv", index=False)
payment.to_csv("output/payment_analysis.csv", index=False)
rfm_out.to_csv("output/rfm_segmentation.csv", index=False)
seg_summary.to_csv("output/rfm_segment_summary.csv", index=False)
gender.to_csv("output/gender_analysis.csv", index=False)

print("   All CSV outputs saved to /output/ folder")
print("\n✅ Analysis complete! Run build_excel.py to create the Excel dashboard.")
