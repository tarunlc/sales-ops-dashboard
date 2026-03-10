# Power BI Dashboard — Setup Guide

## What to Import
After running the ETL pipeline, import these files into Power BI Desktop:

| File | Used For |
|---|---|
| `data/sales_clean.csv` | Main orders table (all visuals) |
| `data/monthly_summary.csv` | Monthly revenue trend chart |
| `data/region_summary.csv` | Region comparison bar chart |

---

## Dashboards to Build

### 1. Overview Page
- **KPI Cards** — Total Revenue, Total Orders, Avg Order Value, Cancellation Rate
- **Line Chart** — Monthly Revenue Trend (month vs total_revenue)
- **Donut Chart** — Order Status Breakdown (Delivered / Pending / Cancelled)

### 2. Regional Performance Page
- **Bar Chart** — Revenue by Region
- **Map Visual** — Orders plotted by region (if geo data available)
- **Table** — Region, Total Orders, Total Revenue, Avg Order Value

### 3. Product Analysis Page
- **Bar Chart** — Top 5 Products by Revenue
- **Stacked Bar** — Category breakdown (Electronics vs Furniture)
- **Scatter Plot** — Units Sold vs Revenue per product

---

## Key DAX Measures

```
Total Revenue = SUM(sales_clean[revenue])

Delivered Revenue = CALCULATE(SUM(sales_clean[revenue]), sales_clean[status] = "Delivered")

Cancellation Rate = 
    DIVIDE(
        COUNTROWS(FILTER(sales_clean, sales_clean[status] = "Cancelled")),
        COUNTROWS(sales_clean),
        0
    ) * 100

Avg Order Value = DIVIDE([Total Revenue], COUNTROWS(sales_clean), 0)
```
