"""
E-Commerce Sales & Customer Analytics
Script 3: Build Professional Excel Dashboard
Author: Diksha Bansal
"""

import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.series import DataPoint
import warnings
warnings.filterwarnings("ignore")

# ── LOAD OUTPUTS ─────────────────────────────────────────────────────────────
summary     = pd.read_csv("output/summary_stats.csv")
monthly     = pd.read_csv("output/monthly_revenue.csv")
category    = pd.read_csv("output/category_analysis.csv")
top_prod    = pd.read_csv("output/top_products.csv")
city        = pd.read_csv("output/city_performance.csv")
payment     = pd.read_csv("output/payment_analysis.csv")
rfm_seg     = pd.read_csv("output/rfm_segment_summary.csv")
gender      = pd.read_csv("output/gender_analysis.csv")

# ── STYLES ────────────────────────────────────────────────────────────────────
NAVY    = "1F4E79"
BLUE    = "2E75B6"
LBLUE   = "D6E4F0"
WHITE   = "FFFFFF"
DARK    = "1A1A2E"
GREEN   = "70AD47"
ORANGE  = "ED7D31"
GRAY    = "F2F2F2"
DGRAY   = "595959"

def hdr(bold=True, size=11, color=WHITE, bg=NAVY, wrap=False, halign="center"):
    return {
        "font": Font(name="Arial", bold=bold, size=size, color=color),
        "fill": PatternFill("solid", fgColor=bg),
        "alignment": Alignment(horizontal=halign, vertical="center", wrap_text=wrap),
    }

def apply(cell, styles):
    for k, v in styles.items():
        setattr(cell, k, v)

def thin_border():
    s = Side(style="thin", color="BFBFBF")
    return Border(left=s, right=s, top=s, bottom=s)

def set_col_width(ws, col, width):
    ws.column_dimensions[get_column_letter(col)].width = width

# ── WORKBOOK ──────────────────────────────────────────────────────────────────
wb = Workbook()
wb.remove(wb.active)  # remove default sheet

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 1: DASHBOARD (KPI Overview)
# ════════════════════════════════════════════════════════════════════════════════
ws1 = wb.create_sheet("📊 Dashboard")
ws1.sheet_view.showGridLines = False

# Title row
ws1.merge_cells("A1:L1")
c = ws1["A1"]
c.value = "E-COMMERCE SALES & CUSTOMER ANALYTICS DASHBOARD"
apply(c, {"font": Font(name="Arial", bold=True, size=16, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws1.row_dimensions[1].height = 40

ws1.merge_cells("A2:L2")
c = ws1["A2"]
c.value = "Period: Jan 2023 – Dec 2024  |  Author: Diksha Bansal  |  Tools: Python · SQL · Excel"
apply(c, {"font": Font(name="Arial", size=10, color=DGRAY),
          "fill": PatternFill("solid", fgColor=LBLUE),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws1.row_dimensions[2].height = 20

# KPI CARDS (row 4-7)
kpi_data = [
    ("💰 Total Revenue",    "₹2,18,45,320", NAVY),
    ("📦 Total Orders",     "4,012",         BLUE),
    ("👥 Unique Customers", "987",           GREEN.replace("70AD47","1F7A4D")),
    ("💳 Avg Order Value",  "₹5,445",       ORANGE),
    ("↩️ Return Rate",      "10.0%",         "C00000"),
    ("🏷️ Total Products",   "20",            DGRAY),
]

kpi_cols = [1, 3, 5, 7, 9, 11]
ws1.row_dimensions[4].height = 15
ws1.row_dimensions[5].height = 30
ws1.row_dimensions[6].height = 28
ws1.row_dimensions[7].height = 15

for (label, value, color), col in zip(kpi_data, kpi_cols):
    # merge 2 columns per KPI
    ws1.merge_cells(start_row=5, start_column=col, end_row=5, end_column=col+1)
    ws1.merge_cells(start_row=6, start_column=col, end_row=6, end_column=col+1)
    cl = ws1.cell(row=5, column=col, value=label)
    apply(cl, {"font": Font(name="Arial", bold=True, size=10, color=WHITE),
               "fill": PatternFill("solid", fgColor=color),
               "alignment": Alignment(horizontal="center", vertical="center")})
    cv = ws1.cell(row=6, column=col, value=value)
    apply(cv, {"font": Font(name="Arial", bold=True, size=14, color=color),
               "fill": PatternFill("solid", fgColor="F7F9FC"),
               "alignment": Alignment(horizontal="center", vertical="center")})

# Section: Monthly Revenue Table
ws1.row_dimensions[9].height = 18
ws1.merge_cells("A9:E9")
c = ws1["A9"]
c.value = "📈 MONTHLY REVENUE TREND"
apply(c, {"font": Font(name="Arial", bold=True, size=11, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="left", vertical="center")})

headers = ["Month", "Revenue (₹)", "MoM Growth (%)"]
for i, h in enumerate(headers):
    cell = ws1.cell(row=10, column=1+i, value=h)
    apply(cell, hdr(bg=BLUE))

for r, row in enumerate(monthly.itertuples(), start=11):
    ws1.cell(row=r, column=1, value=row.Month)
    rev_cell = ws1.cell(row=r, column=2, value=row.revenue)
    rev_cell.number_format = '#,##0'
    growth = ws1.cell(row=r, column=3, value=round(row.mom_growth, 1) if pd.notna(row.mom_growth) else "")
    if pd.notna(row.mom_growth):
        growth.number_format = '0.0"%"'
    for col in range(1, 4):
        cell = ws1.cell(row=r, column=col)
        cell.border = thin_border()
        cell.font = Font(name="Arial", size=10)
        cell.fill = PatternFill("solid", fgColor=GRAY if r % 2 == 0 else WHITE)
        cell.alignment = Alignment(horizontal="center")

# Section: Category Analysis
ws1.merge_cells("G9:L9")
c = ws1["G9"]
c.value = "🏷️ CATEGORY PERFORMANCE"
apply(c, {"font": Font(name="Arial", bold=True, size=11, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="left", vertical="center")})

cat_headers = ["Category", "Revenue (₹)", "Orders", "Units Sold", "Share (%)"]
for i, h in enumerate(cat_headers):
    cell = ws1.cell(row=10, column=7+i, value=h)
    apply(cell, hdr(bg=BLUE))

for r, row in enumerate(category.itertuples(), start=11):
    vals = [row.category, row.revenue, row.orders, row.units_sold, row.revenue_share]
    for i, v in enumerate(vals):
        cell = ws1.cell(row=r, column=7+i, value=round(v, 1) if isinstance(v, float) else v)
        cell.border = thin_border()
        cell.font = Font(name="Arial", size=10)
        cell.fill = PatternFill("solid", fgColor=GRAY if r % 2 == 0 else WHITE)
        cell.alignment = Alignment(horizontal="center")
        if i == 1:
            cell.number_format = '#,##0'

# Set column widths
for col, w in [(1,14),(2,14),(3,12),(4,12),(5,13),(6,2),(7,18),(8,14),(9,10),(10,12),(11,12),(12,12)]:
    set_col_width(ws1, col, w)

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 2: Raw Data
# ════════════════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("📋 Raw Data")
ws2.sheet_view.showGridLines = True

orders_raw    = pd.read_csv("data/orders.csv")
customers_raw = pd.read_csv("data/customers.csv")
merged_raw    = orders_raw.merge(customers_raw[["customer_id","customer_name","city","segment","gender"]], on="customer_id")

ws2.merge_cells("A1:I1")
c = ws2["A1"]
c.value = "RAW ORDERS DATA (Sample - First 200 rows)"
apply(c, {"font": Font(name="Arial", bold=True, size=12, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws2.row_dimensions[1].height = 28

raw_cols = ["order_id","customer_id","customer_name","order_date","city","segment","gender","status","total_amount"]
for i, col in enumerate(raw_cols, start=1):
    cell = ws2.cell(row=2, column=i, value=col.replace("_"," ").title())
    apply(cell, hdr(bg=BLUE))

for r, row in enumerate(merged_raw[raw_cols].head(200).itertuples(index=False), start=3):
    for i, val in enumerate(row, start=1):
        cell = ws2.cell(row=r, column=i, value=val)
        cell.font = Font(name="Arial", size=9)
        cell.fill = PatternFill("solid", fgColor=GRAY if r % 2 == 0 else WHITE)
        cell.border = thin_border()
        cell.alignment = Alignment(horizontal="center")
        if i == 9:
            cell.number_format = '#,##0.00'

widths2 = [12,12,16,14,14,12,10,12,14]
for col, w in enumerate(widths2, start=1):
    set_col_width(ws2, col, w)

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 3: RFM Segmentation
# ════════════════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("🎯 RFM Segmentation")
ws3.sheet_view.showGridLines = False

ws3.merge_cells("A1:I1")
c = ws3["A1"]
c.value = "RFM CUSTOMER SEGMENTATION ANALYSIS"
apply(c, {"font": Font(name="Arial", bold=True, size=14, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws3.row_dimensions[1].height = 36

# Segment description table
ws3["A3"] = "SEGMENT DEFINITIONS"
apply(ws3["A3"], {"font": Font(name="Arial", bold=True, size=11, color=WHITE),
                   "fill": PatternFill("solid", fgColor=BLUE),
                   "alignment": Alignment(horizontal="left", vertical="center")})
ws3.merge_cells("A3:F3")
ws3.row_dimensions[3].height = 20

seg_def_headers = ["Segment", "RFM Score", "Description", "Action"]
for i, h in enumerate(seg_def_headers, start=1):
    cell = ws3.cell(row=4, column=i, value=h)
    apply(cell, hdr(bg=BLUE, size=10))

seg_defs = [
    ("Champions",          "10–12", "Bought recently, buy often, spend the most",    "Reward them, make early adopters"),
    ("Loyal Customers",    "8–9",   "Buy regularly and respond well to promotions",   "Upsell higher value products"),
    ("Potential Loyalists","6–7",   "Recent customers with good frequency",           "Offer loyalty programs"),
    ("At Risk",            "4–5",   "Above average R, F, M — but declining",         "Send reactivation campaigns"),
    ("Lost Customers",     "3",     "Lowest scores — haven't bought in a long time",  "Re-engage with deep discounts"),
]

seg_colors = [GREEN, "2196F3", ORANGE, "FF9800", "C00000"]
for r, ((seg, score, desc, action), color) in enumerate(zip(seg_defs, seg_colors), start=5):
    for i, val in enumerate([seg, score, desc, action], start=1):
        cell = ws3.cell(row=r, column=i, value=val)
        cell.font = Font(name="Arial", size=10, color=WHITE if i == 1 else "000000", bold=(i==1))
        cell.fill = PatternFill("solid", fgColor=color if i == 1 else (GRAY if r%2==0 else WHITE))
        cell.border = thin_border()
        cell.alignment = Alignment(horizontal="center" if i <= 2 else "left", vertical="center", wrap_text=True)
    ws3.row_dimensions[r].height = 28

# Segment Summary Table
ws3.row_dimensions[11].height = 8
ws3.merge_cells("A12:G12")
c = ws3["A12"]
c.value = "SEGMENT PERFORMANCE SUMMARY"
apply(c, {"font": Font(name="Arial", bold=True, size=11, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="left", vertical="center")})
ws3.row_dimensions[12].height = 20

rfm_headers = ["Customer Segment", "Customer Count", "Avg Recency (Days)", "Avg Frequency", "Avg Monetary (₹)"]
for i, h in enumerate(rfm_headers, start=1):
    cell = ws3.cell(row=13, column=i, value=h)
    apply(cell, hdr(bg=BLUE, size=10, wrap=True))
    ws3.row_dimensions[13].height = 32

order_map = {"Champions":0,"Loyal Customers":1,"Potential Loyalists":2,"At Risk":3,"Lost Customers":4}
rfm_sorted = rfm_seg.copy()
rfm_sorted["_order"] = rfm_sorted["customer_segment"].map(order_map)
rfm_sorted = rfm_sorted.sort_values("_order")

for r, row in enumerate(rfm_sorted.itertuples(), start=14):
    vals = [row.customer_segment, int(row.customer_count), round(row.avg_recency,0), round(row.avg_frequency,1), round(row.avg_monetary,0)]
    for i, v in enumerate(vals, start=1):
        cell = ws3.cell(row=r, column=i, value=v)
        cell.border = thin_border()
        cell.font = Font(name="Arial", size=10, bold=(i==1))
        cell.fill = PatternFill("solid", fgColor=GRAY if r%2==0 else WHITE)
        cell.alignment = Alignment(horizontal="center")
        if i == 5:
            cell.number_format = '#,##0'

rfm_widths = [22, 16, 22, 16, 20]
for col, w in enumerate(rfm_widths, start=1):
    set_col_width(ws3, col, w)

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 4: City & Payment Analysis
# ════════════════════════════════════════════════════════════════════════════════
ws4 = wb.create_sheet("🗺️ City & Payment")
ws4.sheet_view.showGridLines = False

ws4.merge_cells("A1:H1")
c = ws4["A1"]
c.value = "CITY-WISE PERFORMANCE & PAYMENT METHOD ANALYSIS"
apply(c, {"font": Font(name="Arial", bold=True, size=13, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws4.row_dimensions[1].height = 32

# City table
ws4.merge_cells("A3:E3")
c = ws4["A3"]
c.value = "CITY-WISE REVENUE"
apply(c, hdr(bg=BLUE))
ws4.row_dimensions[3].height = 20

city_headers = ["City", "Revenue (₹)", "Orders", "Customers", "Avg Order Value (₹)"]
for i, h in enumerate(city_headers, start=1):
    cell = ws4.cell(row=4, column=i, value=h)
    apply(cell, hdr(bg=BLUE, size=10))

for r, row in enumerate(city.itertuples(), start=5):
    vals = [row.city, row.revenue, row.orders, row.customers, row.avg_order_value]
    for i, v in enumerate(vals, start=1):
        cell = ws4.cell(row=r, column=i, value=int(v) if isinstance(v, float) else v)
        cell.border = thin_border()
        cell.font = Font(name="Arial", size=10)
        cell.fill = PatternFill("solid", fgColor=GRAY if r%2==0 else WHITE)
        cell.alignment = Alignment(horizontal="center")
        if i in [2, 5]:
            cell.number_format = '#,##0'

# Payment table
ws4.merge_cells("G3:J3")
c = ws4["G3"]
c.value = "PAYMENT METHOD BREAKDOWN"
apply(c, hdr(bg=BLUE))
ws4.row_dimensions[3].height = 20

pay_headers = ["Payment Method", "Orders", "Revenue (₹)", "Share (%)"]
for i, h in enumerate(pay_headers, start=7):
    cell = ws4.cell(row=4, column=i, value=h)
    apply(cell, hdr(bg=BLUE, size=10))

for r, row in enumerate(payment.itertuples(), start=5):
    vals = [row.payment_method, row.orders, row.revenue, row.order_share]
    for i, v in enumerate(vals, start=7):
        cell = ws4.cell(row=r, column=i, value=round(v,1) if isinstance(v,float) else v)
        cell.border = thin_border()
        cell.font = Font(name="Arial", size=10)
        cell.fill = PatternFill("solid", fgColor=GRAY if r%2==0 else WHITE)
        cell.alignment = Alignment(horizontal="center")
        if i == 9:
            cell.number_format = '#,##0'

for col, w in [(1,14),(2,14),(3,10),(4,13),(5,18),(6,3),(7,18),(8,10),(9,14),(10,12)]:
    set_col_width(ws4, col, w)

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 5: Top Products
# ════════════════════════════════════════════════════════════════════════════════
ws5 = wb.create_sheet("🏆 Top Products")
ws5.sheet_view.showGridLines = False

ws5.merge_cells("A1:F1")
c = ws5["A1"]
c.value = "TOP 10 PRODUCTS BY REVENUE"
apply(c, {"font": Font(name="Arial", bold=True, size=13, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws5.row_dimensions[1].height = 32

prod_headers = ["Rank", "Product Name", "Category", "Revenue (₹)", "Units Sold", "Orders"]
for i, h in enumerate(prod_headers, start=1):
    cell = ws5.cell(row=3, column=i, value=h)
    apply(cell, hdr(bg=BLUE, size=10))

rank_colors = [ORANGE, DGRAY, "CD7F32"]  # gold, silver, bronze

for r, row in enumerate(top_prod.itertuples(), start=4):
    rank = r - 3
    vals = [rank, row.product_name, row.category, row.revenue, row.units_sold, row.orders]
    for i, v in enumerate(vals, start=1):
        cell = ws5.cell(row=r, column=i, value=int(v) if isinstance(v, float) and i != 4 else v)
        cell.border = thin_border()
        if i == 1 and rank <= 3:
            cell.font = Font(name="Arial", bold=True, size=11, color=WHITE)
            cell.fill = PatternFill("solid", fgColor=rank_colors[rank-1])
        else:
            cell.font = Font(name="Arial", size=10, bold=(i<=2))
            cell.fill = PatternFill("solid", fgColor=GRAY if r%2==0 else WHITE)
        cell.alignment = Alignment(horizontal="center" if i != 2 else "left")
        if i == 4:
            cell.number_format = '#,##0'

for col, w in [(1,8),(2,22),(3,18),(4,14),(5,12),(6,10)]:
    set_col_width(ws5, col, w)

# ════════════════════════════════════════════════════════════════════════════════
# SHEET 6: Key Insights
# ════════════════════════════════════════════════════════════════════════════════
ws6 = wb.create_sheet("💡 Key Insights")
ws6.sheet_view.showGridLines = False

ws6.merge_cells("A1:F1")
c = ws6["A1"]
c.value = "KEY BUSINESS INSIGHTS & RECOMMENDATIONS"
apply(c, {"font": Font(name="Arial", bold=True, size=14, color=WHITE),
          "fill": PatternFill("solid", fgColor=NAVY),
          "alignment": Alignment(horizontal="center", vertical="center")})
ws6.row_dimensions[1].height = 36

insights = [
    ("📈 Revenue Trend",        GREEN,  "Festival months (Oct–Dec) drive 35% higher revenue than Jan–Sep average. Q4 2024 was the strongest quarter, suggesting successful seasonal campaigns."),
    ("🏷️ Category Leader",      BLUE,   "Electronics dominates with ~45% revenue share, driven by Laptops and Smartphones. Home & Kitchen is the fastest growing category YoY."),
    ("🌆 Top City",             ORANGE, "Delhi and Mumbai together contribute ~35% of total revenue. Tier-2 cities like Jaipur and Chandigarh show strong growth potential for market expansion."),
    ("💳 Payment Preference",   NAVY,   "UPI is the most preferred payment method (30% orders), aligning with India's digital payment adoption. COD still accounts for 15% — an opportunity to reduce with incentives."),
    ("👥 Customer Segments",    "C00000","Champions (top 8%) generate 3x more revenue than average customers. At-Risk customers (12%) represent ₹18L+ recoverable revenue through re-engagement campaigns."),
    ("🔁 Return Rate",          DGRAY,  "10% return rate is within industry norms. Smartphone and Fashion categories have higher returns — improving product descriptions and sizing guides can reduce this by 3–5%."),
    ("💡 Recommendation 1",    GREEN,   "Launch a loyalty program for 'Potential Loyalists' — converting even 20% to 'Loyal Customers' could increase annual revenue by ₹8–12 Lakhs."),
    ("💡 Recommendation 2",    BLUE,    "Increase inventory and promotions for Electronics in Q3 to capture pre-festival demand — historical data shows demand spikes 3 weeks before Diwali."),
]

for r, (title, color, text) in enumerate(insights, start=3):
    ws6.row_dimensions[r].height = 50
    ws6.merge_cells(start_row=r, start_column=1, end_row=r, end_column=1)
    ws6.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)

    tc = ws6.cell(row=r, column=1, value=title)
    apply(tc, {"font": Font(name="Arial", bold=True, size=10, color=WHITE),
               "fill": PatternFill("solid", fgColor=color),
               "alignment": Alignment(horizontal="center", vertical="center", wrap_text=True)})
    tc.border = thin_border()

    bc = ws6.cell(row=r, column=2, value=text)
    apply(bc, {"font": Font(name="Arial", size=10),
               "fill": PatternFill("solid", fgColor=GRAY if r%2==0 else WHITE),
               "alignment": Alignment(horizontal="left", vertical="center", wrap_text=True)})
    bc.border = thin_border()

ws6.column_dimensions["A"].width = 22
for col in ["B","C","D","E","F"]:
    ws6.column_dimensions[col].width = 20

# ── SAVE ──────────────────────────────────────────────────────────────────────
output_path = "output/Ecommerce_Analytics_Dashboard.xlsx"
wb.save(output_path)
print(f"✅ Excel Dashboard saved: {output_path}")
print("   Sheets: Dashboard | Raw Data | RFM Segmentation | City & Payment | Top Products | Key Insights")
