# Assumptions

> Fill this in **before** analyzing. State each assumption, why it is reasonable, and how the result would change if it were wrong.

**Business question:** _<one sentence>_
**Date / time box:** _<e.g. 45 min analysis>_

## 1. Population & Denominator
- Who is included / excluded (e.g. all customers vs. active customers, internal/test accounts): _..._
- Denominator used for every rate: _..._
- Zero-activity entities kept in the population? (yes/no): _..._

## 2. Time Window & Grain
- Time window (start / end, timezone): _..._
- Grain of the main table (what one row represents): _..._
- Primary key / unique ID column: _..._

## 3. Metric Definitions
| Metric | Definition / formula | Notes |
|---|---|---|
| _e.g. conversion rate_ | _..._ | _..._ |
| _..._ | _..._ | _..._ |

## 4. Cleaning & Missing-Data Rules
- Duplicates: _exact rows dropped / latest record kept per ID / ..._
- Nulls: _kept / imputed with ... / excluded from ..._
- Outliers / invalid values: _..._
- Unmapped keys: _..._

## 5. Hypotheses vs. Evidence
| Statement | Type (hypothesis / evidence) | Evidence or test needed |
|---|---|---|
| _..._ | _hypothesis_ | _..._ |
| _..._ | _evidence_ | _..._ |

## 6. Impact Range (Low / Base / High)
| Scenario | Assumption changed | Estimated impact |
|---|---|---|
| Low | _..._ | _..._ |
| Base | _..._ | _..._ |
| High | _..._ | _..._ |
