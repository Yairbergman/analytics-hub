# QA gate (before sharing any number)

Run this before any number leaves: a slide, a brief, a Slack message, a dashboard or an app refresh. Tick every item, or write why it doesn't apply.

## 1. Definitions and population
- [ ] Metric definition, population and time window written down before the query.
- [ ] **One stated denominator** for every rate/percentage, and it is named in the output.
- [ ] **Same population across every cut** (segments, tabs, charts) — totals reconcile across cuts.
- [ ] Date filters use real dates; **no placeholder dates** left in queries.

## 2. Joins and filters
- [ ] **Join fan-out check:** row count before and after each join; key uniqueness on the joined side (`playbooks/sql-qa-checks.sql` §1).
- [ ] Aggregates (e.g. MRR/ARR) re-summed after joins to confirm no inflation.
- [ ] **Null-safe filters:** `NOT IN`, `<>` and `NOT LIKE` checked for NULLs; `COALESCE`/`IS NULL` handled explicitly (§4).
- [ ] Reclassifications are **zero-sum**: rows move between buckets, total unchanged (§2).

## 3. Reconciliation
- [ ] **One day (or one slice) reconciled against the raw source**; the match is recorded.
- [ ] Metric views / apps checked against their raw source, not only against derived tables.
- [ ] **Independent recount:** recompute the headline number a different way (different query, grouping or tool).

## 4. Concentration and sanity
- [ ] **Top accounts' share** of the metric shown (e.g. top 10 / top 20), so a few large accounts can't hide behind an average.
- [ ] Value ranges, null rates and duplicates profiled (`templates/eda-starter.py`).
- [ ] Known edge cases excluded or labeled (e.g. free usage checks counted as real usage).

## 5. Claims and write-up
- [ ] Answer first; only the points that change the decision.
- [ ] **Every number traces to a rerunnable script** saved with the analysis.
- [ ] Causes without evidence labeled **hypothesis**; impact given as **low / base / high**, estimates marked.
- [ ] Assumptions logged; low-confidence, high-impact assumptions flagged.
- [ ] **Fact-check pass** on every claim, quote and figure against the source.

## 6. Cleanup
- [ ] Scratch tables/views logged and dropped — **no leftover tables** (§5).
- [ ] No raw data or credentials committed.

## Sign-off
| Check | Result | Notes |
|---|---|---|
| Denominator stated | | |
| Population consistent | | |
| Join fan-out | | |
| Raw-source reconciliation (day) | | |
| Independent recount | | |
| Top accounts' share | | |
| Fact-check pass | | |
| Scratch cleanup | | |
