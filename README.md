# Sales Operations Dashboard — SQL + Python + Power BI

A data analytics project that simulates a real-world sales operations reporting pipeline.
Raw transactional data is stored in **MySQL**, queried with **SQL**, cleaned with **Python (Pandas)**,
and visualized in **Power BI** dashboards.

---

## Project Structure

```
sales-ops-dashboard/
│
├── data/
│   └── sales_data.csv          # Raw sales dataset (40 orders, 6 months)
│
├── sql/
│   ├── 01_create_schema.sql    # MySQL database and table creation
│   └── 02_analysis_queries.sql # SQL queries: revenue, trends, top products
│
├── python/
│   └── etl_pipeline.py         # ETL script: load → clean → transform → export
│
├── powerbi/
│   └── powerbi_setup.md        # Dashboard setup guide + DAX measures
│
├── requirements.txt
└── README.md
```

---

## What This Project Does

1. **SQL (MySQL)** — Stores sales data in a structured table. Queries extract:
   - Monthly and weekly revenue trends
   - Revenue and order counts by region
   - Top-selling products and categories
   - Order status breakdown (Delivered / Pending / Cancelled)
   - Top 10 customers by spend

2. **Python (Pandas)** — ETL pipeline that:
   - Loads raw CSV data
   - Cleans and standardizes columns (types, whitespace, nulls)
   - Calculates derived fields (revenue, month, week, day of week)
   - Exports clean summary tables ready for Power BI

3. **Power BI** — Interactive dashboards including:
   - KPI cards (Total Revenue, Avg Order Value, Cancellation Rate)
   - Monthly revenue line chart
   - Region performance bar chart
   - Product category breakdown

---

## How to Run

### Prerequisites
```bash
pip install -r requirements.txt
```

### Step 1 — Set up MySQL
```sql
-- Run in MySQL Workbench or any SQL client
source sql/01_create_schema.sql
-- Then import data/sales_data.csv into the orders table
```

### Step 2 — Run the ETL Pipeline
```bash
cd python
python etl_pipeline.py
```
This generates cleaned CSV files in `/data/` ready for Power BI import.

### Step 3 — Run SQL Queries
Open `sql/02_analysis_queries.sql` in MySQL Workbench and run individual queries
to explore the data and verify metrics.

### Step 4 — Build Power BI Dashboard
Follow the guide in `powerbi/powerbi_setup.md` to import the clean data
and build the dashboards.

---

## Dataset

40 synthetic sales orders across 6 months (Jan–Jun 2024), covering:
- **Regions:** North, South, East, West
- **Categories:** Electronics, Furniture
- **Products:** Laptop, Monitor, Printer, Keyboard, Mouse, Office Chair, Desk Lamp, Whiteboard
- **Statuses:** Delivered, Pending, Cancelled

---

## Tech Stack

| Tool | Purpose |
|---|---|
| MySQL | Structured data storage and SQL querying |
| Python (Pandas, NumPy) | Data cleaning and transformation |
| Power BI | Interactive dashboards and visualization |
| SQL | KPI extraction, aggregations, trend analysis |

---

## Author

**Tarun Chandrasekar Laguduvan**
[LinkedIn](https://www.linkedin.com/in/tarun-chandrasekar-laguduvan-60a704145/) • [GitHub](https://github.com/tarunlc)
