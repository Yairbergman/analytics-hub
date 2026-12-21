# Metric view spec & QA — <metric view name>

Owner: Yair Bergman · Status: draft / approved · Last updated: YYYY-MM-DD

## 1. Purpose
- Business question / decision this serves:
- Who uses it (apps, dashboards, reviews):
- Replaces (old table, if any):

## 2. Sources
| Raw source (`catalog.schema.table`) | Role | Grain | Join keys | Filters applied |
|---|---|---|---|---|
| | | | | |

## 3. Grain
- One row = <e.g. account × date × integration type>
- Uniqueness check query and result:

## 4. Dimensions
| Dimension | Definition | Source column / logic | Notes (reclassifications, NULLs) |
|---|---|---|---|
| | | | |

## 5. Approved metrics
| Metric | Definition | Expression | Denominator | Population | Approved by | Date |
|---|---|---|---|---|---|---|
| | | | | | | |

## 6. DDL (backup before changes)
```sql
-- Save the current DDL here before any change:
-- SHOW CREATE TABLE <metric_view_or_table>;
```

## 7. QA (required before approval)
- [ ] Grain uniqueness verified
- [ ] Join fan-out checked for every join
- [ ] Each approved metric reconciled against the **raw source** for at least one day
- [ ] Independent recount of headline totals
- [ ] Top accounts' share checked
- [ ] Null-safe filters; no placeholder dates
- [ ] Reclassifications are zero-sum (totals unchanged)
- [ ] Refresh guard in place where a past mistake could return

| Metric | Day / slice | Metric view value | Raw source value | Match? |
|---|---|---|---|---|
| | | | | |

## 8. Deprecation and cleanup of old tables
- [ ] Confirmed nothing reads the old table (query history / lineage / consumers asked)
- [ ] Old table DDL saved (section 6)
- [ ] Restore / time-travel window checked and noted: <date until restorable>
- [ ] Old table dropped
- [ ] Scratch objects created during the build logged and dropped ("no leftover tables")

| Object | Type | Created for | Dropped on |
|---|---|---|---|
| | | | |
