"""
E-Commerce Sales & Customer Analytics
Script 1: Generate Realistic Dataset
Author: Diksha Bansal
Description: Generates synthetic e-commerce data simulating a real online store
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

# ── CONFIG ──────────────────────────────────────────────────────────────────
N_CUSTOMERS = 1000
N_ORDERS    = 5000
START_DATE  = datetime(2023, 1, 1)
END_DATE    = datetime(2024, 12, 31)

# ── PRODUCTS ─────────────────────────────────────────────────────────────────
products = [
    {"product_id": "P001", "name": "Laptop",            "category": "Electronics",  "price": 55000},
    {"product_id": "P002", "name": "Smartphone",        "category": "Electronics",  "price": 25000},
    {"product_id": "P003", "name": "Wireless Earbuds",  "category": "Electronics",  "price": 3500},
    {"product_id": "P004", "name": "Smartwatch",        "category": "Electronics",  "price": 12000},
    {"product_id": "P005", "name": "Bluetooth Speaker", "category": "Electronics",  "price": 4500},
    {"product_id": "P006", "name": "Running Shoes",     "category": "Fashion",      "price": 3200},
    {"product_id": "P007", "name": "Formal Shirt",      "category": "Fashion",      "price": 1200},
    {"product_id": "P008", "name": "Denim Jeans",       "category": "Fashion",      "price": 1800},
    {"product_id": "P009", "name": "Handbag",           "category": "Fashion",      "price": 2500},
    {"product_id": "P010", "name": "Sunglasses",        "category": "Fashion",      "price": 900},
    {"product_id": "P011", "name": "Mixer Grinder",     "category": "Home & Kitchen","price": 4200},
    {"product_id": "P012", "name": "Air Fryer",         "category": "Home & Kitchen","price": 6500},
    {"product_id": "P013", "name": "Bed Sheets Set",    "category": "Home & Kitchen","price": 1500},
    {"product_id": "P014", "name": "Water Purifier",    "category": "Home & Kitchen","price": 8900},
    {"product_id": "P015", "name": "Yoga Mat",          "category": "Sports",       "price": 800},
    {"product_id": "P016", "name": "Dumbbells Set",     "category": "Sports",       "price": 2200},
    {"product_id": "P017", "name": "Cricket Bat",       "category": "Sports",       "price": 1600},
    {"product_id": "P018", "name": "Python Programming","category": "Books",        "price": 650},
    {"product_id": "P019", "name": "Data Science Book", "category": "Books",        "price": 750},
    {"product_id": "P020", "name": "Novel - Bestseller","category": "Books",        "price": 350},
]
products_df = pd.DataFrame(products)

# ── CUSTOMERS ─────────────────────────────────────────────────────────────────
cities    = ["Delhi","Mumbai","Bangalore","Hyderabad","Chennai","Pune","Kolkata","Jaipur","Ahmedabad","Chandigarh"]
city_weights = [0.18,0.17,0.15,0.12,0.10,0.09,0.08,0.05,0.04,0.02]

genders  = ["Male", "Female"]
segments = ["New", "Regular", "Premium"]

customer_ids = [f"C{str(i).zfill(4)}" for i in range(1, N_CUSTOMERS + 1)]
customers = []
for cid in customer_ids:
    age = int(np.random.normal(32, 9))
    age = max(18, min(65, age))
    customers.append({
        "customer_id":   cid,
        "customer_name": f"Customer_{cid}",
        "age":           age,
        "gender":        random.choice(genders),
        "city":          random.choices(cities, weights=city_weights)[0],
        "segment":       random.choices(segments, weights=[0.4, 0.4, 0.2])[0],
        "join_date":     (START_DATE + timedelta(days=random.randint(0, 300))).strftime("%Y-%m-%d"),
    })
customers_df = pd.DataFrame(customers)

# ── ORDERS ────────────────────────────────────────────────────────────────────
date_range = (END_DATE - START_DATE).days
payment_methods = ["Credit Card", "Debit Card", "UPI", "Net Banking", "Cash on Delivery"]
payment_weights  = [0.25, 0.20, 0.30, 0.10, 0.15]
statuses = ["Delivered", "Returned", "Cancelled"]
status_weights = [0.80, 0.10, 0.10]

orders = []
order_items = []
order_num = 1

for _ in range(N_ORDERS):
    order_id    = f"ORD{str(order_num).zfill(5)}"
    customer    = random.choice(customer_ids)
    order_date  = START_DATE + timedelta(days=random.randint(0, date_range))
    # simulate seasonal peaks (Oct-Dec festival season)
    if order_date.month in [10, 11, 12]:
        if random.random() < 0.3:
            m = random.choice([10,11,12])
            try:
                order_date = order_date.replace(month=m)
            except ValueError:
                pass

    n_items   = random.choices([1, 2, 3, 4], weights=[0.5, 0.3, 0.15, 0.05])[0]
    chosen    = random.sample(products, n_items)
    status    = random.choices(statuses, weights=status_weights)[0]
    payment   = random.choices(payment_methods, weights=payment_weights)[0]

    order_total = 0
    for prod in chosen:
        qty      = random.randint(1, 3)
        discount = round(random.uniform(0, 0.25), 2)
        line_rev = round(prod["price"] * qty * (1 - discount), 2)
        order_total += line_rev
        order_items.append({
            "order_id":   order_id,
            "product_id": prod["product_id"],
            "product_name": prod["name"],
            "category":   prod["category"],
            "quantity":   qty,
            "unit_price": prod["price"],
            "discount":   discount,
            "line_revenue": line_rev,
        })

    orders.append({
        "order_id":       order_id,
        "customer_id":    customer,
        "order_date":     order_date.strftime("%Y-%m-%d"),
        "order_month":    order_date.strftime("%Y-%m"),
        "order_year":     order_date.year,
        "status":         status,
        "payment_method": payment,
        "total_amount":   round(order_total, 2),
    })
    order_num += 1

orders_df      = pd.DataFrame(orders)
order_items_df = pd.DataFrame(order_items)

# ── SAVE TO CSV ───────────────────────────────────────────────────────────────
customers_df.to_csv("data/customers.csv",   index=False)
orders_df.to_csv("data/orders.csv",         index=False)
order_items_df.to_csv("data/order_items.csv", index=False)
products_df.to_csv("data/products.csv",     index=False)

print("✅ Dataset generated successfully!")
print(f"   Customers  : {len(customers_df)}")
print(f"   Orders     : {len(orders_df)}")
print(f"   Order Items: {len(order_items_df)}")
print(f"   Products   : {len(products_df)}")
