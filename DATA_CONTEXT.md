# Data Context (Fill Once Per Dataset Before Analysis)

Inspired by `nimrodfisher/data-analytics-skills`. Fill this file **once** right after profiling and ERD approval, before writing any analysis queries.

---

## 1. Tables & Grain
| Table | File / Source | Row Count | Grain (what 1 row represents) | Primary Key | Date Range |
|---|---|---:|---|---|---|
| `_table_1_` | `data/raw/...` | `0` | One row per ... | `id` | `YYYY-MM-DD` to `YYYY-MM-DD` |
| `_table_2_` | `data/raw/...` | `0` | One row per ... | `id` | `YYYY-MM-DD` to `YYYY-MM-DD` |

---

## 2. Join Keys & Cardinality
| Left Table | Right Table | Join Key(s) | Approved Cardinality | Unmapped / Orphan Rate | Safe Join Pattern |
|---|---|---|---|---:|---|
| `_left_` | `_right_` | `key_id` | `1:N` / `N:1` / `M:N` | `0.0%` | `LEFT JOIN` (pre-aggregate N-side) |

---

## 3. Approved Metric Definitions
| Metric | Exact Formula (Numerator / Denominator) | Population / Exclusions | Source Table(s) |
|---|---|---|---|
| `_Primary KPI_` | `COUNT(DISTINCT ...) / COUNT(DISTINCT ...)` | Exclude test & internal accounts | `_table_` |
| `_Secondary KPI_` | `SUM(...)` | Active paying accounts only | `_table_` |

---

## 4. Known Gotchas & Business Rules
- **Test / internal accounts:** _How to identify and exclude (e.g., `email LIKE '%@company.com'`, `is_test = TRUE`)._
- **Active definition:** _What counts as "active" (e.g., ≥1 billable event in last 30 days, not login/health-check calls)._
- **Soft deletes / status flags:** _Whether deleted or cancelled rows stay in the table (`deleted_at IS NULL`)._
- **Timezone & date boundary:** _Raw timestamp timezone (UTC vs. local) and reporting day cutoff._
- **Currency / units:** _Cents vs. dollars, seconds vs. milliseconds, ARR vs. MRR._
- **Known anomalies / backfill gaps:** _Dates with missing logs, migrations, or schema changes._
