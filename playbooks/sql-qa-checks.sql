-- Reusable QA checks (Databricks SQL). Replace <placeholders> before running.
-- Companion to standards/QA_GATE.md.

-- =====================================================================
-- 1. Join fan-out check
-- =====================================================================
-- 1a. Is the right-hand key unique? Any rows here mean the join can fan out.
SELECT <right_key>, COUNT(*) AS n
FROM <right_table>
GROUP BY <right_key>
HAVING COUNT(*) > 1
ORDER BY n DESC;

-- 1b. Row count and a summed measure before vs after the join.
SELECT 'before' AS stage, COUNT(*) AS rows, SUM(<measure>) AS measure_sum
FROM <left_table>
UNION ALL
SELECT 'after', COUNT(*), SUM(l.<measure>)
FROM <left_table> l
LEFT JOIN <right_table> r ON l.<left_key> = r.<right_key>;
-- "after" rows or measure_sum > "before" => fan-out.

-- =====================================================================
-- 2. Zero-sum reclassification check
-- =====================================================================
-- Rows move between buckets; the total must stay the same.
WITH old AS (
  SELECT <old_bucket_col> AS bucket, COUNT(*) AS n
  FROM <old_table>
  WHERE <date_col> BETWEEN '<start_date>' AND '<end_date>'
  GROUP BY <old_bucket_col>
),
new AS (
  SELECT <new_bucket_col> AS bucket, COUNT(*) AS n
  FROM <new_view>
  WHERE <date_col> BETWEEN '<start_date>' AND '<end_date>'
  GROUP BY <new_bucket_col>
)
SELECT 'old' AS version, SUM(n) AS total FROM old
UNION ALL
SELECT 'new', SUM(n) FROM new;

-- Side-by-side bucket comparison to see what moved where.
-- (The CTEs are repeated because they only exist for one statement.)
WITH old AS (
  SELECT <old_bucket_col> AS bucket, COUNT(*) AS n
  FROM <old_table>
  WHERE <date_col> BETWEEN '<start_date>' AND '<end_date>'
  GROUP BY <old_bucket_col>
),
new AS (
  SELECT <new_bucket_col> AS bucket, COUNT(*) AS n
  FROM <new_view>
  WHERE <date_col> BETWEEN '<start_date>' AND '<end_date>'
  GROUP BY <new_bucket_col>
)
SELECT COALESCE(o.bucket, n.bucket) AS bucket, o.n AS old_n, n.n AS new_n,
       COALESCE(n.n, 0) - COALESCE(o.n, 0) AS diff
FROM old o
FULL OUTER JOIN new n ON o.bucket = n.bucket
ORDER BY bucket;

-- =====================================================================
-- 3. Single-day raw-source reconciliation
-- =====================================================================
SELECT 'derived' AS source, COUNT(DISTINCT <entity_id>) AS entities, SUM(<measure>) AS measure_sum
FROM <derived_table_or_metric_view>
WHERE <date_col> = '<check_date>'
UNION ALL
SELECT 'raw', COUNT(DISTINCT <entity_id>), SUM(<measure>)
FROM <raw_source_table>
WHERE <date_col> = '<check_date>'
  AND <raw_population_filters>;
-- The two rows should match (or the difference should be explained and logged).

-- =====================================================================
-- 4. Null-safe filter patterns
-- =====================================================================
-- Bad:  WHERE col NOT IN (SELECT x FROM other)   -- returns nothing if other.x has NULLs
-- Good:
SELECT *
FROM <table> t
WHERE NOT EXISTS (
  SELECT 1 FROM <other> o WHERE o.<x> = t.<col>
);

-- Bad:  WHERE status <> 'cancelled'              -- drops rows where status IS NULL
-- Good:
SELECT *
FROM <table>
WHERE status <> 'cancelled' OR status IS NULL;

-- Check how many rows a filter drops because of NULLs:
SELECT
  COUNT(*) AS rows,
  SUM(CASE WHEN <col> IS NULL THEN 1 ELSE 0 END) AS null_rows,
  SUM(CASE WHEN <col> NOT IN (<values>) THEN 1 ELSE 0 END) AS kept_by_not_in,
  SUM(CASE WHEN <col> NOT IN (<values>) OR <col> IS NULL THEN 1 ELSE 0 END) AS kept_null_safe
FROM <table>;

-- Placeholder date check: look for sentinel / default dates.
SELECT <date_col>, COUNT(*) AS n
FROM <table>
WHERE <date_col> IN (DATE '1900-01-01', DATE '1970-01-01', DATE '9999-12-31')
   OR <date_col> IS NULL
GROUP BY <date_col>;

-- =====================================================================
-- 5. Scratch-table cleanup check ("no leftover tables")
-- =====================================================================
-- List tables in a working schema, newest first, to find leftovers.
SELECT table_catalog, table_schema, table_name, table_type, created, last_altered, created_by
FROM <catalog>.information_schema.tables
WHERE table_schema = '<working_schema>'
ORDER BY last_altered DESC;

-- Find likely scratch objects by naming pattern.
SELECT table_schema, table_name, created
FROM <catalog>.information_schema.tables
WHERE table_name RLIKE '(?i)(^tmp_|^temp_|_tmp$|_temp$|scratch|_bak$|_old$)'
ORDER BY created DESC;

-- Drop after confirming nothing depends on it (save DDL first):
-- SHOW CREATE TABLE <catalog>.<schema>.<scratch_table>;
-- DROP TABLE IF EXISTS <catalog>.<schema>.<scratch_table>;
