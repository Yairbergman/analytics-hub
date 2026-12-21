-- sample_queries.sql
-- Reusable SQL patterns for the interview. ANSI SQL, works in DuckDB / Postgres / Databricks.
-- Replace table and column names (customers, orders, ...) with the actual dataset.
-- Table names below are placeholders for a typical customers / orders / products schema.

-- =====================================================================
-- 1. DATA QA CHECKS
-- =====================================================================

-- 1a. Row counts per table
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders;

-- 1b. Unique ID check: row_count should equal distinct_ids; duplicates = difference
SELECT
    COUNT(*)                              AS row_count,
    COUNT(DISTINCT customer_id)           AS distinct_ids,
    COUNT(*) - COUNT(DISTINCT customer_id) AS duplicate_ids,
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS null_ids
FROM customers;

-- Same check, listing the duplicated IDs
SELECT customer_id, COUNT(*) AS n
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY n DESC;

-- 1c. Nulls in numeric columns (count and share)
SELECT
    COUNT(*)                                                        AS row_count,
    SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END)                 AS null_amount,
    ROUND(100.0 * SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END)
          / NULLIF(COUNT(*), 0), 2)                                 AS null_amount_pct,
    SUM(CASE WHEN quantity IS NULL THEN 1 ELSE 0 END)               AS null_quantity,
    SUM(CASE WHEN amount < 0 THEN 1 ELSE 0 END)                     AS negative_amount
FROM orders;

-- 1d. Unmapped foreign keys: orders whose customer_id has no match in customers
SELECT COUNT(*) AS unmapped_orders
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

-- Same idea for orders -> products
SELECT o.product_id, COUNT(*) AS unmapped_rows
FROM orders o
LEFT JOIN products p
    ON o.product_id = p.product_id
WHERE p.product_id IS NULL
GROUP BY o.product_id
ORDER BY unmapped_rows DESC;

-- =====================================================================
-- 2. WINDOW FUNCTION: ROW_NUMBER() DEDUPLICATION (keep latest record per ID)
-- =====================================================================

WITH ranked AS (
    SELECT
        c.*,
        ROW_NUMBER() OVER (
            PARTITION BY c.customer_id
            ORDER BY c.updated_at DESC
        ) AS rn
    FROM customers c
)
SELECT *
FROM ranked
WHERE rn = 1;          -- one row per customer_id: the most recently updated

-- Inspect what would be removed (rn > 1) before deleting/filtering anything
-- SELECT * FROM ranked WHERE rn > 1;

-- =====================================================================
-- 3. LEFT JOIN PRESERVING ZERO-ORDER CUSTOMERS
-- =====================================================================
-- Starting from customers keeps customers with no orders in the population,
-- so rates / averages use the full denominator instead of only buyers.

SELECT
    c.customer_id,
    c.segment,
    COUNT(o.order_id)              AS order_count,     -- 0 for customers with no orders
    COALESCE(SUM(o.amount), 0)     AS total_revenue    -- 0 instead of NULL
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.segment
ORDER BY total_revenue DESC;

-- Population-level summary with zero-order customers included
WITH per_customer AS (
    SELECT
        c.customer_id,
        COUNT(o.order_id)          AS order_count,
        COALESCE(SUM(o.amount), 0) AS total_revenue
    FROM customers c
    LEFT JOIN orders o
        ON c.customer_id = o.customer_id
    GROUP BY c.customer_id
)
SELECT
    COUNT(*)                                                   AS customers_total,
    SUM(CASE WHEN order_count = 0 THEN 1 ELSE 0 END)           AS customers_zero_orders,
    ROUND(100.0 * SUM(CASE WHEN order_count > 0 THEN 1 ELSE 0 END)
          / NULLIF(COUNT(*), 0), 2)                            AS pct_customers_with_orders,
    ROUND(AVG(total_revenue), 2)                               AS avg_revenue_per_customer
FROM per_customer;
