-- ============================================================
-- Sales Operations Dashboard
-- File: 01_create_schema.sql
-- Description: Creates the database and tables for the
--              Sales Operations reporting pipeline.
-- ============================================================

CREATE DATABASE IF NOT EXISTS sales_ops_db;
USE sales_ops_db;

-- ------------------------------------------------------------
-- Orders Table — core transactional data
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS orders (
    order_id      INT PRIMARY KEY,
    order_date    DATE NOT NULL,
    customer_name VARCHAR(100),
    region        VARCHAR(50),
    product       VARCHAR(100),
    category      VARCHAR(50),
    quantity      INT,
    unit_price    DECIMAL(10, 2),
    status        VARCHAR(20)
);
