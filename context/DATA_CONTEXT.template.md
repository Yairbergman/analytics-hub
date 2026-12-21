# Data context — <domain / project name>

> Copy this file per domain (e.g. `search`, `api-mcp`, `crm`). Keep definitions here; keep raw data out of the repo.

Last updated: YYYY-MM-DD · Owner: Yair Bergman

## 1. Scope and questions
- What this context covers:
- Main business questions:
- Stakeholders / decisions it feeds:

## 2. Tables and sources
| Table (`catalog.schema.table`) | Type (raw / derived / metric view) | Grain (one row = …) | Primary / join keys | Refresh | Owner | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |

## 3. Join map
| Left table | Right table | Join keys | Expected relationship (1:1 / 1:N / N:1) | Fan-out risk | Checked on |
|---|---|---|---|---|---|
| | | | | | |

## 4. Metric definitions
| Metric | Definition (plain language) | Numerator | Denominator | Population / filters | Time window | Source table | Approved by |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## 5. Dimensions and segments
| Dimension | Values | Source | Gotchas |
|---|---|---|---|
| | | | |

## 6. Business gotchas
- Known misclassifications (e.g. traffic without a partner header landing in "Direct"):
- Events that look like usage but aren't (e.g. free checks, lookups):
- Columns with NULLs that break `NOT IN` / `<>` filters:
- Placeholder or sentinel dates:
- Large accounts that dominate a metric:
- Deprecated tables that must not be used:

## 7. Reconciliation anchors
| Metric | Raw source | Slice used (e.g. one day) | Last reconciled | Result |
|---|---|---|---|---|
| | | | | |

## 8. Assumptions log
| Date | Assumption | Confidence | Impact if wrong | Status |
|---|---|---|---|---|
| | | low/med/high | low/med/high | open/confirmed |
