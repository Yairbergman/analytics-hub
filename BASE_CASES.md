# Base Case Scenarios — Interview Data Playbooks

Fast-scan playbooks for the 13 most common data issues in a 45-minute analytics interview. Every detection and fix snippet is kept under 5 lines.

## Interview Trap Radar

Scan at Step 1. Flag only traps the data actually triggers. The reviewer re-checks the analytical ones before findings go out.

| Trap | How to spot | Standard fix |
|---|---|---|
| 1. Partial period / MTD cliff | `max(date)` is before the period end | Exclude the partial period from trends, or compare same-day MTD (days 1–N) |
| 2. New vs. existing mix shift | Headline moved, but new and existing customers did not | Split New vs. Existing and show volume share |
| 3. Revenue normalization: Monthly vs. Annual | Mix of monthly and annual billing in one total | Normalize to MRR = `annual ÷ 12`. Keep cash collected separate from recurring MRR/ARR |
| 4. Right-censoring / immature cohorts | Recent signups have not had the full window | Restrict the denominator to `signup_date <= max_date - window` |
| 5. Unit-of-analysis mismatch: Account vs. Seat vs. ARR | Account count and ARR (or seats) tell different stories | Check both the unweighted account count and the ARR/seat-weighted view |
| 6. Calendar & weekday mix | Periods have different lengths or weekday counts | Normalize to a daily average, or compare weekday-matched periods |
| 7. Missing zero-activity rows / survivorship bias | Inactive accounts or users never appear in the event table | `LEFT JOIN` from the master `accounts` / `users` table |
| 8. Gross vs. Net, refunds, FX, & test accounts | Mixed currency, negative/refund rows, or internal email domains | Check these in Step 1. Exclude or label them before any total |
| 9. Mean vs. Median & average-of-ratios | Skewed durations or spend; rates averaged across groups | Use median + P90 for skewed durations/spend. Overall rates = `SUM(num) / SUM(den)` |

---

## 1. Missing Values
**Symptom:** Nulls silently shrink denominators, skew averages, or drop rows in `WHERE col != 'x'` filters.
**Rule:** Drop only if rows are unrecoverable (<1–2% and random); fill only when zero/default is business-true (e.g., no orders = `0`); otherwise flag (`is_missing_*`) and keep in the denominator.

**Detect (pandas):**
```python
nulls = df.isna().sum()
pd.DataFrame({"nulls": nulls, "pct": (nulls / len(df) * 100).round(2)})[nulls > 0]
```

**Fix (pandas / SQL):**
```python
df["amount_missing"] = df["amount"].isna()
df["amount_clean"] = df["amount"].fillna(0)  # only when null truly means 0
# SQL filter without dropping nulls: WHERE COALESCE(status, '') != 'test'
```

---

## 2. Duplicates (Exact Rows vs. Business-Key Dupes)
**Symptom:** Inflated totals/counts from repeated event rows or multiple snapshots per entity ID.

**Detect (pandas / SQL):**
```python
print("Exact dupes:", df.duplicated().sum())
print("Key dupes:", df.duplicated(subset=["order_id"]).sum())
# SQL: SELECT order_id, COUNT(*) FROM orders GROUP BY 1 HAVING COUNT(*) > 1;
```

**Fix (SQL `ROW_NUMBER` dedup / pandas):**
```sql
WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) AS rn
  FROM orders
) SELECT * FROM ranked WHERE rn = 1;
```

---

## 3. Type Mismatches & Silent Coercion Traps
**Symptom:** Numbers or dates stored as strings (`"$1,200"`, `"N/A"`, `"2026/01/05"`), causing wrong sorts or silent `NaN`s on cast.

**Detect (pandas):**
```python
bad_num = pd.to_numeric(df["amount"], errors="coerce").isna() & df["amount"].notna()
bad_dt = pd.to_datetime(df["created_at"], errors="coerce").isna() & df["created_at"].notna()
print("Unparseable amount:", bad_num.sum(), "| Unparseable date:", bad_dt.sum())
```

**Fix (pandas):**
```python
df["amount"] = pd.to_numeric(df["amount"].astype(str).str.replace(r"[$, ]", "", regex=True), errors="coerce")
df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
```

---

## 4. Join Explosions (1:N Row Multiplication)
**Symptom:** Joining two tables multiplies rows and silently doubles revenue or event counts.

**Detect (pandas / SQL):**
```python
joined = orders.merge(customers, on="customer_id", how="left")
assert len(joined) == len(orders), f"Fan-out! {len(orders)} -> {len(joined)}"
# SQL: compare SELECT COUNT(*), SUM(amount) before vs. after JOIN
```

**Fix (aggregate right table to join grain first):**
```sql
WITH cust_agg AS (
  SELECT customer_id, MAX(segment) AS segment FROM customers GROUP BY 1
)
SELECT o.*, c.segment FROM orders o LEFT JOIN cust_agg c USING (customer_id);
```

---

## 5. Orphan Keys (`LEFT JOIN` vs. `INNER JOIN`)
**Symptom:** `INNER JOIN` quietly drops records with missing/unmapped foreign keys (e.g., zero-order customers or deleted accounts).

**Detect (SQL):**
```sql
SELECT COUNT(*) AS orphan_rows
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;
```

**Fix (SQL — keep full denominator with `LEFT JOIN`):**
```sql
SELECT c.customer_id, COUNT(o.order_id) AS order_cnt, COALESCE(SUM(o.amount), 0) AS revenue
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY 1;
```

---

## 6. Timezone & Timestamp Issues
**Symptom:** Mixed date formats or UTC vs. local offsets shift daily cohorts and create false midnight/weekend spikes.

**Detect (pandas):**
```python
ts = pd.to_datetime(df["event_time"], errors="coerce", utc=True)
print("Invalid:", ts.isna().sum(), "| Min/Max UTC:", ts.min(), "->", ts.max())
```

**Fix (pandas — normalize all timestamps to UTC first, then convert once for display):**
```python
df["event_time_utc"] = pd.to_datetime(df["event_time"], format="mixed", utc=True)
df["event_date_utc"] = df["event_time_utc"].dt.date
```

---

## 7. Outliers (IQR Method)
**Symptom:** A handful of extreme values or whales distort the mean (e.g., average order value or session duration).
**Rule:** Investigate first (real whale vs. logging bug); report median + top-N share; cap (winsorize) only for sensitivity checks; remove only confirmed data errors and log it in `ASSUMPTIONS.md`.

**Detect (pandas):**
```python
q1, q3 = df["amount"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = df[(df["amount"] < q1 - 1.5 * iqr) | (df["amount"] > q3 + 1.5 * iqr)]
print(f"Outliers: {len(outliers)} ({len(outliers)/len(df):.1%})")
```

**Fix (flag + sensitivity check without silently deleting):**
```python
df["is_outlier"] = (df["amount"] < q1 - 1.5 * iqr) | (df["amount"] > q3 + 1.5 * iqr)
df["amount_capped"] = df["amount"].clip(lower=q1 - 1.5 * iqr, upper=q3 + 1.5 * iqr)
```

---

## 8. Schema Drift Between Files
**Symptom:** A column is renamed, reordered, or missing across monthly exports/CSVs, causing silent `NaN` columns on `pd.concat`.

**Detect (pandas):**
```python
c1, c2 = set(df1.columns), set(df2.columns)
print("Only in file 1:", c1 - c2, "| Only in file 2:", c2 - c1)
```

**Fix (pandas — normalize + explicit rename map before concat):**
```python
rename_map = {"userId": "user_id", "ts": "event_time"}
dfs = [d.rename(columns=rename_map) for d in [df1, df2]]
combined = pd.concat(dfs, ignore_index=True, sort=False)
```

---

## 9. Simpson's Paradox
**Symptom:** An aggregate trend reverses or disappears once data is split by a lurking segment (e.g., mix shift between Enterprise and SMB).
**Mini-example:** Overall conversion rose from **10% → 12%** only because Enterprise share jumped from 20% to 60%, even though Enterprise fell (20% → 18%) and SMB fell (7.5% → 3%).

**Detect (pandas — compare overall vs. stratified):**
```python
overall = df.groupby("period")["converted"].mean()
by_seg = df.groupby(["period", "segment"])["converted"].agg(["count", "mean"])
print("Overall:\n", overall, "\n\nBy segment:\n", by_seg)
```

**Fix (SQL — weight-hold / segment-stratified comparison):**
```sql
SELECT segment, period, COUNT(*) AS n, AVG(converted) AS conv_rate
FROM events
GROUP BY 1, 2 ORDER BY 1, 2;
```

---

## 10. Join Fan-Out (Aggregate Inflation on 1:N)
**Symptom:** Joining a 1-row header table (`orders`) to an N-row child table (`order_items`) repeats `order_total` per line item and silently inflates revenue.

**Detect (SQL — check count & sum before vs. after join):**
```sql
SELECT 'orders_raw' AS src, COUNT(*) AS rows, SUM(order_total) AS rev FROM orders
UNION ALL
SELECT 'after_join', COUNT(*), SUM(o.order_total)
FROM orders o JOIN order_items i ON o.order_id = i.order_id;
```

**Fix (SQL — pre-aggregate the N-side to the 1-side grain before joining):**
```sql
WITH items_agg AS (
  SELECT order_id, COUNT(*) AS item_cnt, SUM(item_price) AS items_rev
  FROM order_items GROUP BY 1
)
SELECT o.order_id, o.order_total, i.item_cnt, i.items_rev
FROM orders o LEFT JOIN items_agg i ON o.order_id = i.order_id;
```

---

## 11. A/B Test Readouts
**Symptom:** Calling a winner too early ("peeking") or ignoring Sample Ratio Mismatch (SRM) produces false positives.
**Rule ("Don't peek"):** Commit sample size and runtime (≥1 full weekly cycle) upfront; never stop early just because `p < 0.05`.

**Detect (pandas — SRM sanity check + variant comparison):**
```python
split = df.groupby("variant")["user_id"].nunique()
print("Split %:\n", (split / split.sum() * 100).round(2))  # expect ~50/50
print(df.groupby("variant")["converted"].agg(["count", "mean"]))
```

**Fix (Python — two-proportion z-test + relative lift):**
```python
from statsmodels.stats.proportion import proportions_ztest
g = df.groupby("variant")["converted"].agg(["sum", "count"])
stat, pval = proportions_ztest(g["sum"], g["count"])
print(f"Rel lift: {(g['mean'] if 'mean' in g else g['sum']/g['count']).pct_change().iloc[-1]:.1%}, p={pval:.4f}")
```

---

## 12. Root-Cause Investigation ("Why Did Metric X Move?")
**Symptom:** A headline KPI jumped or dropped and stakeholders ask "why?" — guessing without decomposing wastes time.
**Checklist (run in order):**
1. **Data/logging:** Did row counts, nulls, or tracking break on a single date?
2. **Time:** Step-change (release/outage) vs. gradual drift vs. day-of-week seasonality?
3. **Segment (mix vs. rate):** Did volume shift across segments, or did conversion fall *inside* one segment?
4. **Cohort / Whales:** Are top-5 accounts or one signup cohort driving >50% of the delta?

**Detect (SQL — period-over-period decomposition by segment):**
```sql
SELECT segment,
  SUM(CASE WHEN period = 'before' THEN metric END) AS before_val,
  SUM(CASE WHEN period = 'after'  THEN metric END) AS after_val,
  SUM(CASE WHEN period = 'after'  THEN metric END) - SUM(CASE WHEN period = 'before' THEN metric END) AS delta
FROM metrics_table GROUP BY 1 ORDER BY ABS(delta) DESC;
```

---

## 13. Funnel Analysis
**Symptom:** Measuring conversion from raw event counts instead of distinct users per stage overstates completion and hides where users drop.

**Detect & Compute (SQL — distinct users + stage-to-stage drop-off):**
```sql
WITH stages AS (
  SELECT stage_order, stage_name, COUNT(DISTINCT user_id) AS users
  FROM funnel_events GROUP BY 1, 2
)
SELECT stage_name, users,
  ROUND(100.0 * users / LAG(users) OVER (ORDER BY stage_order), 1) AS step_conv_pct,
  ROUND(100.0 * users / FIRST_VALUE(users) OVER (ORDER BY stage_order), 1) AS overall_conv_pct
FROM stages ORDER BY stage_order;
```
