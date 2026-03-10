-- ============================================================
-- Sales Operations Dashboard
-- File: 02_analysis_queries.sql
-- Description: Core SQL queries used to extract KPIs and
--              performance metrics for Power BI dashboards.
-- ============================================================

USE sales_ops_db;

-- ------------------------------------------------------------
-- 1. Total Revenue by Month
-- ------------------------------------------------------------
SELECT
    DATE_FORMAT(order_date, '%Y-%m')    AS month,
    SUM(quantity * unit_price)          AS total_revenue,
    COUNT(order_id)                     AS total_orders
FROM orders
WHERE status = 'Delivered'
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY month;


-- ------------------------------------------------------------
-- 2. Revenue by Region
-- ------------------------------------------------------------
SELECT
    region,
    SUM(quantity * unit_price)  AS total_revenue,
    COUNT(order_id)             AS total_orders,
    ROUND(AVG(quantity * unit_price), 2) AS avg_order_value
FROM orders
WHERE status = 'Delivered'
GROUP BY region
ORDER BY total_revenue DESC;


-- ------------------------------------------------------------
-- 3. Top 5 Best-Selling Products (by Revenue)
-- ------------------------------------------------------------
SELECT
    product,
    category,
    SUM(quantity)               AS units_sold,
    SUM(quantity * unit_price)  AS total_revenue
FROM orders
WHERE status = 'Delivered'
GROUP BY product, category
ORDER BY total_revenue DESC
LIMIT 5;


-- ------------------------------------------------------------
-- 4. Order Status Breakdown (Delivered / Pending / Cancelled)
-- ------------------------------------------------------------
SELECT
    status,
    COUNT(order_id)                                     AS order_count,
    ROUND(COUNT(order_id) * 100.0 / SUM(COUNT(order_id)) OVER (), 2) AS percentage
FROM orders
GROUP BY status
ORDER BY order_count DESC;


-- ------------------------------------------------------------
-- 5. Weekly Revenue Trend
-- ------------------------------------------------------------
SELECT
    YEARWEEK(order_date, 1)         AS year_week,
    MIN(order_date)                 AS week_start,
    SUM(quantity * unit_price)      AS weekly_revenue,
    COUNT(order_id)                 AS orders_placed
FROM orders
WHERE status = 'Delivered'
GROUP BY YEARWEEK(order_date, 1)
ORDER BY year_week;


-- ------------------------------------------------------------
-- 6. Category Performance Comparison
-- ------------------------------------------------------------
SELECT
    category,
    SUM(quantity * unit_price)      AS total_revenue,
    SUM(quantity)                   AS units_sold,
    COUNT(DISTINCT product)         AS unique_products
FROM orders
WHERE status = 'Delivered'
GROUP BY category
ORDER BY total_revenue DESC;


-- ------------------------------------------------------------
-- 7. Customers with Highest Spend (Top 10)
-- ------------------------------------------------------------
SELECT
    customer_name,
    region,
    COUNT(order_id)                 AS total_orders,
    SUM(quantity * unit_price)      AS total_spend
FROM orders
WHERE status = 'Delivered'
GROUP BY customer_name, region
ORDER BY total_spend DESC
LIMIT 10;
