"""
Sales Operations Dashboard
File: etl_pipeline.py
Description: Loads raw sales CSV, cleans and transforms the data
             using Pandas, and exports clean datasets ready for
             MySQL import and Power BI visualization.
"""

import pandas as pd
import numpy as np
import os

# ── Config ──────────────────────────────────────────────────────────────────
RAW_DATA_PATH  = "../data/sales_data.csv"
OUTPUT_DIR     = "../data/"

# ── Step 1: Load Raw Data ────────────────────────────────────────────────────
print("Loading raw data...")
df = pd.read_csv(RAW_DATA_PATH)

print(f"  Rows loaded    : {len(df)}")
print(f"  Columns        : {list(df.columns)}")
print(f"  Missing values :\n{df.isnull().sum()}\n")


# ── Step 2: Data Cleaning ────────────────────────────────────────────────────
print("Cleaning data...")

# Convert order_date to proper datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Strip whitespace from string columns
str_cols = ["customer_name", "region", "product", "category", "status"]
for col in str_cols:
    df[col] = df[col].str.strip().str.title()

# Ensure numeric columns are correct types
df["quantity"]   = pd.to_numeric(df["quantity"],   errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

# Drop rows where critical fields are null
df.dropna(subset=["order_id", "order_date", "quantity", "unit_price"], inplace=True)

print(f"  Rows after cleaning: {len(df)}\n")


# ── Step 3: Feature Engineering ─────────────────────────────────────────────
print("Calculating derived columns...")

df["revenue"]     = df["quantity"] * df["unit_price"]
df["month"]       = df["order_date"].dt.to_period("M").astype(str)
df["week"]        = df["order_date"].dt.isocalendar().week.astype(int)
df["year"]        = df["order_date"].dt.year
df["day_of_week"] = df["order_date"].dt.day_name()


# ── Step 4: Summary Tables (mirrors SQL query outputs) ───────────────────────
print("Building summary tables...\n")

# --- Monthly Revenue ---
monthly = (
    df[df["status"] == "Delivered"]
    .groupby("month")
    .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "count"))
    .reset_index()
)
print("Monthly Revenue:")
print(monthly.to_string(index=False))

# --- Revenue by Region ---
by_region = (
    df[df["status"] == "Delivered"]
    .groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        total_orders=("order_id", "count"),
        avg_order_value=("revenue", "mean"),
    )
    .round(2)
    .sort_values("total_revenue", ascending=False)
    .reset_index()
)
print("\nRevenue by Region:")
print(by_region.to_string(index=False))

# --- Order Status Breakdown ---
status_counts = df["status"].value_counts().reset_index()
status_counts.columns = ["status", "count"]
status_counts["percentage"] = (status_counts["count"] / len(df) * 100).round(2)
print("\nOrder Status Breakdown:")
print(status_counts.to_string(index=False))

# --- Top Products ---
top_products = (
    df[df["status"] == "Delivered"]
    .groupby(["product", "category"])
    .agg(units_sold=("quantity", "sum"), total_revenue=("revenue", "sum"))
    .sort_values("total_revenue", ascending=False)
    .head(5)
    .reset_index()
)
print("\nTop 5 Products by Revenue:")
print(top_products.to_string(index=False))


# ── Step 5: Export Clean Data ────────────────────────────────────────────────
print("\nExporting cleaned files...")

clean_path   = os.path.join(OUTPUT_DIR, "sales_clean.csv")
monthly_path = os.path.join(OUTPUT_DIR, "monthly_summary.csv")
region_path  = os.path.join(OUTPUT_DIR, "region_summary.csv")

df.to_csv(clean_path, index=False)
monthly.to_csv(monthly_path, index=False)
by_region.to_csv(region_path, index=False)

print(f"  Saved: {clean_path}")
print(f"  Saved: {monthly_path}")
print(f"  Saved: {region_path}")
print("\nETL pipeline complete. Files ready for Power BI import.")
