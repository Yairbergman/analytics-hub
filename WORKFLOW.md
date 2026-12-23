# Interview workflow (45-min analysis + 45-min readout)

Timed interview runbook. Show how Yair thinks, visibly and calmly. Slow and verified beats fast and invented.

---

## Progress Bar (every reply)

Print this at the top of **every** message. Keep a STOP gate at `🔄` until Yair approves.

1. `Data Mapping`
2. `Data Cleanup`
3. `ERD & Grain Gate` (STOP)
4. `Business Question & Metrics` (STOP)
5. `Targeted Analysis`
6. `Visuals`
7. `Reviewer Gate` (STOP)
8. `Executive Readout`

```text
Progress: [██░░░░░░] 2/8 — Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain Gate | ⬜ 4. Question & Metrics | ⬜ 5. Analysis | ⬜ 6. Visuals | ⬜ 7. Reviewer Gate | ⬜ 8. Readout
```

Markers: `✅` done, `🔄` current, `⬜` not started. One `█` per completed stage.

---

## Who decides what

| Who | What |
|---|---|
| **Bot, without asking** | Load data, profile (`scripts/load_and_profile.py`), mechanical prep (`snake_case`, trim whitespace) |
| **Yair, after a proposal** | ERD, grain, joins, business question, any analytical claim, any data change |

At every gate the bot:
1. Shows a **proposal** with evidence (counts, sample rows, query used).
2. Lists what is **uncertain**.
3. **Stops** and waits for Yair.

The bot never:
- decides grain, keys, or relationships on its own
- runs analysis queries before the business question is signed off
- states a finding, cause, or number that is not from a saved, rerunnable query or script
- fills gaps with guesses — if unknown, say "unknown" and ask
- changes data (dedupe, drop rows, fill nulls) until Yair approves

---

## Gate 1 visuals

**Quick Brief first.** Right after the Progress Bar, and before the Table Map, Clean now, or anything else, print **Quick Brief: Files & Questions**. Keep it to a 5-second orientation. Do not answer the questions here.

**Files received** — 1 plain-English line per file:
- Data file: `filename` — what it is — N rows × M columns
- Prompt or notes: `filename` — doc type (interview prompt, column notes, etc.)

**Questions / What's being asked** — short bullets for every question or deliverable in the task doc.
If no question file was provided yet, one line: *No question file yet. We'll define the business question at Step 4.*

**Table Map.** One Markdown table per source file. Row count and column count in the header.

| Column | Plain-English Meaning | Type | Null % | Distinct | Unique or Multiple Rows? |
|---|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _..._ | `Unique (1:1)` or `Multiple rows (1:N)` |

- Define domain/cloud jargon on first use. Example: `Principal` = "the actor/who: human user, role, or service making the call".
- `Unique (1:1)` = one value per row, candidate key.
- `Multiple rows (1:N)` = repeats, e.g. `12 distinct / 17,916 rows`.

Then split issues into two buckets. Do not mix them.

**Clean now (true data bugs)** — exact duplicate rows, corrupt/unparseable rows, broken timestamps/types, impossible values:

| Issue | Evidence | Suggested fix |
|---|---|---|
| _..._ | exact count/% | _..._ |

Keep this table short. Ask Yair before changing data.

**Notes for later (metric and domain)** — blank optional columns, internal/service rows, which ID groups actors, how to define read vs write or failures:

- One-line bullets only.
- **Do not ask for approval at Step 1.**
- After the business question is chosen, revisit only the notes that matter.

**Proposed entities and grain:**

| Proposed entity | Source table(s) | Proposed grain (one row = ...) | Candidate key | Evidence |
|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _e.g. rows = distinct key_ |

**Proposed relationships** as a Mermaid ERD, labeled proposed until approved:

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : "places (proposed 1:N)"
    ORDERS }o--|| PRODUCTS : "contains (proposed N:1)"
    CUSTOMERS {
        string customer_id PK
        string segment
    }
    ORDERS {
        string order_id PK
        string customer_id FK
        float amount
    }
```

For each proposed edge, show FK match rate, unmapped keys, and whether a join changes the row count (fan-out). Use `sql/sample_queries.sql`.

Keep these visuals in the notebook or analysis folder so the reasoning stays visible.

---

## 45-minute runbook

### Stage 1 · Data Mapping (Min 0–5)
- Put the file in `data/raw/`.
- Run `python3 scripts/load_and_profile.py data/raw/<file>.csv` (add `--id-col` if known).
- After the Progress Bar, show the **Quick Brief: Files & Questions**, then the **Table Map**, then **Clean now**, then **Notes for later**.

### Stage 2 · Data Cleanup
- Mechanical prep only: `notebooks/02_cleaning.ipynb` → `data/cleaned/` (`snake_case`, trim whitespace).
- Clean now items wait for Yair, including exact duplicate rows. Do not drop rows, fill nulls, or dedupe on a business key without approval.
- Show shape, dtypes, nulls, exact duplicates, and unique ID check.

### Stage 3 · ERD & Grain Gate (Min 5–12)
- Propose Table Map (if not already approved), entities, grain, keys, 1:N / M:N relationships, and a Mermaid `erDiagram`, with evidence.
- Yair reviews and corrects.

> **STOP: Yair approves schema, grain, and relationships before moving on.**

### Stage 4 · Business Question & Metrics (Min 12–17)
- Write the business question in one sentence: *who* decides *what*, based on *which metric*.
- Put it at the top of `README.md` and in `ASSUMPTIONS.md`.
- Fill `ASSUMPTIONS.md`: population, denominator, time window, grain, metric definitions, cleaning rules, hypotheses vs evidence, low / base / high.
- Fill `DATA_CONTEXT.md` once: tables, grain, join keys, approved metrics, known gotchas.
- Revisit only the Notes for later that matter for this question.
- Agree on 2–4 targeted questions. No ad-hoc exploration before sign-off.

> **STOP: Yair approves the business question and assumptions before any analysis query runs.**

### Stage 5 · Targeted Analysis (Min 17–33)
- Run only the agreed questions (`notebooks/03_analysis.ipynb`, `sql/`): headline metrics, segment cuts, concentration, low / base / high impact.
- Every number comes from a saved query or script.
- QA each result with `standards/QA_GATE.md`.
- Present each result as: **observation (number + source)** → **interpretation (*hypothesis* if unproven)** → **open questions**.

> **STOP: Yair approves each finding before Visuals.**

### Stage 6 · Visuals
- Build charts in `notebooks/04_visualizations.ipynb`: one takeaway per chart, takeaway as title, labeled axes.
- Approved findings only.

### Stage 7 · Reviewer Gate (Min 33–38)
Before the interviewer sees anything, switch to an **adversarial reviewer** and try to break every conclusion:
1. **Alternative explanations:** mix shift, self-selection, seasonality, logging change, top-account skew.
2. **Trap check (`BASE_CASES.md`):** Simpson's paradox, 1:N join fan-out, orphan keys dropped by `INNER JOIN`, whale distortion, A/B peeking or SRM.
3. **What would change the answer:** the cut, metric, or missing data that would flip or weaken the recommendation.

> **STOP: Yair approves or rejects each challenge before the presentation.**

### Stage 8 · Executive Readout (Min 38–45)
Follow `templates/PRESENTATION_TEMPLATE.md`. Do not invent a new structure.

1. **Executive Summary (Answer First):** 1–2 line headline + up to 4 KPIs + 1 recommendation.
2. **Product Journey Flowchart & Step-to-Step CVR:** flowchart with step CVR % on every arrow + stage table.
3. **Metric Definitions & Hard Guardrails:** Activation, Adoption, Retention, Efficiency / North Star, Risks & Hard Guardrails.
4. **Findings & Segmentation:** mandatory segment cut; cohort retention; concentration; mix breakdown.
5. **Prioritized Recommendation, Rollout Plan & Caveats:** Impact × Effort; upside vs risks; action table; 30 / 60 / 90-day plan; Reviewer Gate caveats.

Zero fluff: answer first; findings only; 1 chart = 1 takeaway with exact numbers; max 1–2 short lines per card; define jargon on first use; never show a blended average without the segment cut when segments diverge. Approved findings only.

> **STOP: Yair reviews every number and claim before presenting.**

---

## Presentation (45-min readout)

1. Confirm Reviewer Gate is approved.
2. Fill the 5 slides in `templates/PRESENTATION_TEMPLATE.md` with approved findings only.
3. Apply the zero-fluff rule on every slide.
4. Yair reviews every number and claim before the readout.

---

## Quick checklist

- [ ] Progress Bar on every reply
- [ ] Quick Brief: Files & Questions at the top of Step 1 (files + questions, before Table Map)
- [ ] Table Map (Unique vs Multiple rows per column)
- [ ] Clean now listed; Yair approved any data change
- [ ] Notes for later listed as bullets; no Step 1 approval asked
- [ ] Mechanical prep only
- [ ] Table Map + ERD shown → **Yair approved**
- [ ] Business question + `ASSUMPTIONS.md` → **Yair approved**
- [ ] Only targeted analyses; every number traceable
- [ ] `DATA_CONTEXT.md` filled once
- [ ] QA gate passed; facts separated from hypotheses
- [ ] Visuals from approved findings
- [ ] **Reviewer Gate passed** → **Yair approved/rejected each challenge**
- [ ] 5-slide readout from `templates/PRESENTATION_TEMPLATE.md` → final review
