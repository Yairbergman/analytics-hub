# Interview Workflow (45-min analysis + 45-min readout)

Step-by-step runbook for a timed data analytics interview. Goal: show **how Yair thinks**, visibly and calmly, from minute one. Slow and verified beats fast and invented.

---

## Visible Step Progress Bar (EVERY reply)

Print this compact **Progress Bar** at the top of **every single message** so Yair always knows where he is in the 45-minute flow.

Exact 8 stages:

1. `Data Mapping`
2. `Data Cleanup`
3. `ERD & Grain Gate` (STOP)
4. `Business Question & Metrics` (STOP)
5. `Targeted Analysis`
6. `Visuals`
7. `Reviewer Gate` (STOP)
8. `Executive Readout`

Template:

```text
Progress: [██░░░░░░] 2/8 — Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain Gate | ⬜ 4. Question & Metrics | ⬜ 5. Analysis | ⬜ 6. Visuals | ⬜ 7. Reviewer Gate | ⬜ 8. Readout
```

Markers: `✅` completed, `🔄` current, `⬜` not started. Fill one `█` per completed stage (8 blocks total). After a STOP gate, keep the current stage at `🔄` until Yair approves.

---

## Core principle: separation of concerns

| Who | What | Why |
|---|---|---|
| **Bot, autonomous** (cheap to verify) | Load the data, basic profiling (`scripts/load_and_profile.py`, `notebooks/01_data_profile.ipynb`), mechanical cleaning (`notebooks/02_cleaning.ipynb`: snake_case, trim whitespace, drop exact duplicates) | Output is printed and can be checked in seconds |
| **Human-in-the-loop gates** (bot **proposes**, never decides) | ERD and entity / grain identification, 1:N and M:N relationship mapping, business question formulation, **any analytical claim**, and any business-rule data fix | These shape the whole analysis; a wrong assumption here breaks everything after it |

At every gate the bot:
1. Shows a **proposal** with the evidence behind it (counts, sample rows, query used).
2. Lists what is **uncertain** or assumed.
3. **Stops** and waits for Yair to review, correct and approve.

The bot never:
- decides the grain, keys or relationships on its own;
- writes or runs analysis queries before the business question is signed off;
- states a finding, cause or number that is not produced by a saved, rerunnable query or script;
- fills gaps with guesses. If something is unknown, it says "unknown" and asks;
- applies a business-rule fix (deduping, dropping rows, filling nulls) until Yair approves the action item.

---

## Visual workflow from minute one

Every gate produces something Yair can look at and reason over on screen. **Table Map first.**

1. **Table Map** — one clean Markdown table **per source table/file**. Put the row count and column count in the header.

| Column | Plain-English Meaning | Type | Null % | Distinct | Unique or Multiple Rows? |
|---|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _..._ | `Unique (1:1)` or `Multiple rows (1:N)` |

Rules for the Table Map:
- **Never use unexplained domain/cloud jargon.** Define terms on first use. Example: `Principal` = "the actor/who: human user, role, or service making the call".
- `Unique or Multiple Rows?` must be scannable in 2 seconds:
  - **`Unique (1:1)`** — one value per row, candidate primary key.
  - **`Multiple rows (1:N)`** — repeats across rows, e.g. `12 distinct / 17,916 rows`.

2. **Issues & Proposed Action Items** — whenever a data-quality issue is flagged (duplicates, nulls, orphan keys, type mismatches, timezone issues, outliers, etc.), do not only report the symptom:

| Issue | Evidence (exact count/%) | Suggested Action Item (with options if ambiguous) | Needs Approval? |
|---|---|---|---|
| _..._ | _..._ | _..._ | Yes / No |

Business-rule fixes wait for Yair's approval of the chosen action item.

3. **Proposed entities and grain**:

| Proposed entity | Source table(s) | Proposed grain (one row = ...) | Candidate key | Evidence |
|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _e.g. rows = distinct key_ |

4. **Proposed relationships** as a Mermaid ERD (label each as proposal until approved):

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

5. **Relationship checks** behind each proposed edge: match rate of the FK, share of unmapped keys, and whether joining changes the row count (fan-out). Use `sql/sample_queries.sql` (unmapped keys, unique ID checks, LEFT JOIN keeping zero-activity entities).

Keep these visuals in the notebook or a markdown file in the analysis folder so the reasoning path stays visible during the presentation.

---

## 45-minute analysis runbook

### Stage 1 · Data Mapping (Min 0–5)
- Put the file in `data/raw/`.
- Run `python3 scripts/load_and_profile.py data/raw/<file>.csv` (add `--id-col` if known).
- Optionally run `notebooks/01_data_profile.ipynb`.
- Show the **Table Map first**: one Markdown table per source table/file, with row count and column count in the header.
- Required columns: `Column`, `Plain-English Meaning`, `Type`, `Null %`, `Distinct`, `Unique or Multiple Rows?`.
- Flag every data-quality issue in the **Issues & Proposed Action Items** table.

### Stage 2 · Data Cleanup
- Mechanical cleaning only: `notebooks/02_cleaning.ipynb` → `data/cleaned/` (`snake_case`, trim whitespace, drop exact duplicate rows).
- Any judgment call (dropping rows, filling nulls, dedup rule per ID) is a proposed action item, not applied silently.
- Output to review: shape, dtypes, nulls, exact duplicates, unique ID check, and the Issues table with suggested actions.

### Stage 3 · ERD & Grain Gate (Min 5–12)
- Bot proposes: Table Map (if not already approved), entities and grain, keys, 1:N / M:N relationships, Mermaid `erDiagram`, with evidence per proposal.
- Yair reviews and corrects.

> **STOP: Yair approves the schema, grain and relationships before moving on.**

### Stage 4 · Business Question & Metrics (Min 12–17)
- Write the business question in one sentence: *who* decides *what*, based on *which metric*.
- Write it at the top of `README.md` and in `ASSUMPTIONS.md`.
- Fill `ASSUMPTIONS.md`: population & denominator, time window & grain, metric definitions, cleaning rules, hypotheses vs. evidence, low / base / high.
- Fill `DATA_CONTEXT.md` once (tables, grain, join keys, approved metric definitions, known gotchas).
- Agree on 2–4 targeted questions that answer the business question. **No ad-hoc exploration before sign-off.**

> **STOP: Yair approves the business question and assumptions before any analysis query runs.**

### Stage 5 · Targeted Analysis (Min 17–33)
- Run only the agreed questions (`notebooks/03_analysis.ipynb`, `sql/`): headline metrics, segment breakdowns, concentration check, low / base / high impact range.
- Every number comes from a saved query or script.
- QA each result with `standards/QA_GATE.md`: join fan-out, one denominator, same population across cuts, top accounts' share, reconcile one slice with raw data.
- Bot presents each result as: **observation (number + source)** → **interpretation (labeled hypothesis if not proven)** → **open questions**.

> **STOP: Yair approves each finding before moving to Visuals.**

### Stage 6 · Visuals
- Build charts in `notebooks/04_visualizations.ipynb`: one takeaway per chart, takeaway as title, labeled axes.
- Use approved findings only.

### Stage 7 · Reviewer Gate (Min 33–38, Mandatory Pre-Presentation Challenge)
Before showing anything to the interviewer, the bot switches to an **adversarial reviewer** (mirroring what a sharp interviewer will ask) and tries to break every conclusion:
1. **Alternative explanations:** list plausible confounders (mix shift, self-selection, seasonality, logging change, top-account skew).
2. **Paradox & trap check (`BASE_CASES.md`):** explicitly check for Simpson's paradox, 1:N join fan-out, orphan keys dropped by `INNER JOIN`, outlier/whale distortion, and A/B peeking or SRM.
3. **What would change the answer:** state concretely what cut, metric, or missing data would flip or weaken the recommendation.

> **STOP: Yair approves or rejects each challenge before building the presentation.**

### Stage 8 · Executive Readout (Min 38–45)
- Follow `templates/PRESENTATION_TEMPLATE.md`. Build every final readout in this exact 5-slide structure:
  1. **Executive Summary (Answer First):** 1–2 line headline + up to 4 headline KPIs + 1 concrete Recommendation callout.
  2. **Product Journey Flowchart & Step-to-Step CVR:** horizontal Mermaid flowchart with step CVR % on every arrow + Stage | Entered | Converted | Step CVR | Cumulative CVR | Primary Drop-off Driver table.
  3. **Metric Definitions & Hard Guardrails:** 4-column table defining Activation, Adoption, Retention, Efficiency / North Star, and Risks & Hard Guardrails.
  4. **Findings & Segmentation (1 Chart = 1 Takeaway):** mandatory Segment × Dimension heatmap + segment table; cohort retention curve; concentration / friction ranking; mix / composition breakdown.
  5. **Prioritized Recommendation, Rollout Plan & Caveats:** Impact × Effort 2×2; upside vs. risks; Action table with #1 emphasized; 30 / 60 / 90-day plan; Reviewer Gate caveats.
- **Zero-fluff rule:** answer first; findings only — no filler paragraphs, no methodology essays, no meta-commentary. 1 chart = 1 crisp headline takeaway with exact numbers. Max 1–2 short lines per card/slide. Define domain/cloud jargon in plain English on first use. Neutral text + at most 2–3 chart colors. Never show blended averages without a segment cut when segments diverge.
- Use approved findings only. Write limitations honestly on Slide 5.

> **STOP: Yair does a final review of every number and claim before presenting.**

---

## Presentation workflow (45-min readout)

Every final readout uses `templates/PRESENTATION_TEMPLATE.md`. Do not invent a new structure.

1. Confirm Reviewer Gate is approved.
2. Fill the **5 slides** in `templates/PRESENTATION_TEMPLATE.md` with approved findings only:
   1. **Executive Summary (Answer First)**
   2. **Product Journey Flowchart & Step-to-Step CVR**
   3. **Metric Definitions & Hard Guardrails**
   4. **Findings & Segmentation (1 Chart = 1 Takeaway)** — mandatory segmentation cut
   5. **Prioritized Recommendation, Rollout Plan & Caveats**
3. Apply the **zero-fluff rule** on every slide: answer first; findings only; 1 chart = 1 numbered takeaway; max 1–2 short lines per card/slide.
4. Yair reviews every number and claim before the readout.

---

## Quick checklist under pressure

- [ ] Progress Bar printed on every reply
- [ ] Table Map shown first (one table per source file; Unique vs Multiple rows per column)
- [ ] Data-quality issues listed with suggested action items → **Yair approved any business-rule fix**
- [ ] Data profiled; mechanical cleaning only
- [ ] Table Map + ERD shown → **Yair approved**
- [ ] Business question written down + `ASSUMPTIONS.md` filled → **Yair approved**
- [ ] Only targeted analyses run; every number traceable
- [ ] `DATA_CONTEXT.md` filled once (tables, grain, keys, metrics, gotchas)
- [ ] QA gate passed; facts separated from hypotheses
- [ ] Visuals built from approved findings
- [ ] **Reviewer Gate passed** (alternative explanations, paradox checks, what flips the answer) → **Yair approved/rejected each challenge**
- [ ] Findings approved → 5-slide executive readout assembled from `templates/PRESENTATION_TEMPLATE.md` (zero fluff) → final review
