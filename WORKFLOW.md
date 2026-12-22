# Interview Workflow (45-min analysis + 45-min readout)

Step-by-step runbook for a timed data analytics interview. Goal: show **how Yair thinks**, visibly and calmly, from minute one. Slow and verified beats fast and invented.

---

## Core principle: separation of concerns

| Who | What | Why |
|---|---|---|
| **Bot, autonomous** (cheap to verify) | Load the data, basic profiling (`scripts/load_and_profile.py`, `notebooks/01_data_profile.ipynb`), mechanical cleaning (`notebooks/02_cleaning.ipynb`: snake_case, trim whitespace, drop exact duplicates) | Output is printed and can be checked in seconds |
| **Human-in-the-loop gates** (bot **proposes**, never decides) | ERD and entity / grain identification, 1:N and M:N relationship mapping, business question formulation, **any analytical claim** | These shape the whole analysis; a wrong assumption here breaks everything after it |

At every gate the bot:
1. Shows a **proposal** with the evidence behind it (counts, sample rows, query used).
2. Lists what is **uncertain** or assumed.
3. **Stops** and waits for Yair to review, correct and approve.

The bot never:
- decides the grain, keys or relationships on its own;
- writes or runs analysis queries before the business question is signed off;
- states a finding, cause or number that is not produced by a saved, rerunnable query or script;
- fills gaps with guesses. If something is unknown, it says "unknown" and asks.

---

## Visual workflow from minute one

Every gate produces something Yair can look at and reason over on screen:

1. **Column map table** (Markdown), one row per column:

| Table | Column | Type | Example values | Null % | Distinct | Proposed role (PK / FK / attribute / measure / timestamp) | Confidence |
|---|---|---|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _..._ | _..._ | _..._ | high / med / low |

2. **Proposed entities and grain**:

| Proposed entity | Source table(s) | Proposed grain (one row = ...) | Candidate key | Evidence |
|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _e.g. rows = distinct key_ |

3. **Proposed relationships** as a Mermaid ERD (label each as proposal until approved):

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

4. **Relationship checks** behind each proposed edge: match rate of the FK, share of unmapped keys, and whether joining changes the row count (fan-out). Use `sql/sample_queries.sql` (unmapped keys, unique ID checks, LEFT JOIN keeping zero-activity entities).

Keep these visuals in the notebook or a markdown file in the analysis folder so the reasoning path stays visible during the presentation.

---

## 45-minute analysis runbook

### Min 0–5 · Load & Profile (autonomous)
- Put the file in `data/raw/`.
- Run `python3 scripts/load_and_profile.py data/raw/<file>.csv` (add `--id-col` if known).
- Optionally run `notebooks/01_data_profile.ipynb`.
- Output to review: shape, dtypes, nulls, exact duplicates, unique ID check.
- Mechanical cleaning only: `notebooks/02_cleaning.ipynb` → `data/cleaned/`. Any judgment call (dropping rows, filling nulls, dedup rule per ID) is proposed, not applied silently.

### Min 5–12 · Visual Schema & ERD Gate
- Bot proposes: column map table, entities and grain, keys, 1:N / M:N relationships, Mermaid `erDiagram`, with evidence per proposal.
- Yair reviews and corrects.

> **STOP: Yair approves the schema, grain and relationships before moving on.**

### Min 12–17 · Business Question & Assumptions Gate
- Write the business question in one sentence: *who* decides *what*, based on *which metric*.
- Write it at the top of `README.md` and in `ASSUMPTIONS.md`.
- Fill `ASSUMPTIONS.md`: population & denominator, time window & grain, metric definitions, cleaning rules, hypotheses vs. evidence, low / base / high.
- Agree on 2–4 targeted questions that answer the business question. **No ad-hoc exploration before sign-off.**

> **STOP: Yair approves the business question and assumptions before any analysis query runs.**

### Min 17–33 · Targeted Analysis & QA Gate
- Run only the agreed questions (`notebooks/03_analysis.ipynb`, `sql/`): headline metrics, segment breakdowns, concentration check, low / base / high impact range.
- Every number comes from a saved query or script.
- QA each result with `standards/QA_GATE.md`: join fan-out, one denominator, same population across cuts, top accounts' share, reconcile one slice with raw data.
- Bot presents each result as: **observation (number + source)** → **interpretation (labeled hypothesis if not proven)** → **open questions**.

> **STOP: Yair approves each finding before moving to the Reviewer Gate.**

### Min 33–38 · Reviewer Gate (Mandatory Pre-Presentation Challenge)
Before showing anything to the interviewer, the bot switches to an **adversarial reviewer** (mirroring what a sharp interviewer will ask) and tries to break every conclusion:
1. **Alternative explanations:** list plausible confounders (mix shift, self-selection, seasonality, logging change, top-account skew).
2. **Paradox & trap check (`BASE_CASES.md`):** explicitly check for Simpson's paradox, 1:N join fan-out, orphan keys dropped by `INNER JOIN`, outlier/whale distortion, and A/B peeking or SRM.
3. **What would change the answer:** state concretely what cut, metric, or missing data would flip or weaken the recommendation.

> **STOP: Yair approves or rejects each challenge before building the presentation.**

### Min 38–45 · Presentation Assembly
- Build charts in `notebooks/04_visualizations.ipynb`: one takeaway per chart, takeaway as title, labeled axes.
- Fill the presentation template (below) with approved findings only.
- Write limitations and open questions honestly.

> **STOP: Yair does a final review of every number and claim before presenting.**

---

## Presentation workflow (45-min readout)

1. **Collect examples.** Yair uploads presentations or dashboards he likes.
2. **Analyze style.** For each example, note: layout and structure, color palette, chart types, typography, density, how numbers are highlighted.
3. **Ask Yair's UI preference** (e.g. Looker-style dashboard vs. simple slide deck) and adapt the template to it.
4. **Build the reusable template** with these sections:
   1. **Executive Summary**: the answer in 2–3 sentences.
   2. **Problem Definition**: the approved business question, scope, population and time window.
   3. **Brief Methodology**: data used, cleaning, grain and joins (can reuse the ERD visual), assumptions.
   4. **3–5 Findings with Numbers**: each finding tied to a verified script or query (name the file).
   5. **One Concrete Recommendation**: specific action, expected impact as low / base / high, and how to measure it.
5. Yair reviews the template and the content before the readout.

---

## Quick checklist under pressure

- [ ] Data profiled; issues noted
- [ ] Column map + ERD shown → **Yair approved**
- [ ] Business question written down + `ASSUMPTIONS.md` filled → **Yair approved**
- [ ] Only targeted analyses run; every number traceable
- [ ] `DATA_CONTEXT.md` filled once (tables, grain, keys, metrics, gotchas)
- [ ] QA gate passed; facts separated from hypotheses
- [ ] **Reviewer Gate passed** (alternative explanations, paradox checks, what flips the answer) → **Yair approved/rejected each challenge**
- [ ] Findings approved → presentation assembled → final review
