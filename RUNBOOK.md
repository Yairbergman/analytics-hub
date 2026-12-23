# Runbook: 45-minute analysis, 45-minute readout

The one page to keep open during a case. The bot does the mechanical work and proposes. Yair approves every step that shapes the analysis.

| Min | Step | Output | Gate |
|---|---|---|---|
| 0–5 | Load, profile, mechanical cleaning | Printed profile, `data/cleaned/` | none |
| 5–12 | Schema, grain, relationships | Column map, ERD, `DATA_CONTEXT.md` | **STOP 1** |
| 12–17 | Business question, assumptions | `ASSUMPTIONS.md` | **STOP 2** |
| 17–33 | Targeted analysis and QA | `sql/`, `notebooks/03_analysis.ipynb` | **STOP 3**, per finding |
| 33–38 | Reviewer challenge | List of challenges and what would flip each answer | **STOP 4** |
| 38–45 | Charts and readout | `notebooks/04_visualizations.ipynb`, brief | **STOP 5**, final read |

At every stop the bot shows the proposal with its evidence (counts, sample rows, query), lists what is uncertain, and waits.

## 0–5 · Load and profile

```bash
python3 scripts/load_and_profile.py data/raw/<file>.csv --id-col <id_column>
```

- Check shape, types, nulls, exact duplicates and the unique ID.
- Allowed without asking: snake_case names, trimmed text, exact duplicate rows dropped.
- Anything else (filling nulls, dropping rows, a dedup rule per ID) is proposed first.

**Paste to start:**
```text
This is an analytics interview task. Read the question file and the data structure, run a basic profile, and show me the columns and proposed relationships between tables. No analysis yet, no conclusions. I approve every step before you continue.
```

## 5–12 · Schema and grain → STOP 1

The bot shows four things:
1. **Column map:** table, column, type, example values, null %, distinct, proposed role (PK / FK / attribute / measure / timestamp), confidence.
2. **Entities and grain:** entity, source table, "one row = ...", candidate key, evidence.
3. **Proposed ERD** in Mermaid, marked as proposed:

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : "places (proposed 1:N)"
    ORDERS }o--|| PRODUCTS : "contains (proposed N:1)"
```

4. **Relationship checks:** key match rate, orphan share, row count before and after each join (`sql/sample_queries.sql`).

**Paste to correct:**
```text
Fix the relationship between X and Y, it's many-to-many.
```
```text
The grain of table X is one row per [entity] per [time unit]. Update the ERD and show me again before continuing.
```

Once approved, fill `DATA_CONTEXT.md`.

## 12–17 · Question and assumptions → STOP 2

- One sentence: *who* decides *what*, based on *which metric*.
- In `ASSUMPTIONS.md`: population, denominator, time window, metric definitions, cleaning rules, hypotheses.
- Agree on 2–4 targeted questions. No analysis query runs before sign-off.

**Paste to lock it:**
```text
Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
```

## 17–33 · Analysis and QA → STOP 3

- Run only the agreed questions. Every number comes from a saved query or script.
- Look up the matching trap in `BASE_CASES.md`, then run `standards/QA_GATE.md`.
- Present each result as: observation (number and source), interpretation (marked *hypothesis* if unproven), open questions.

**Paste to move to SQL:**
```text
Approved. Move to SQL: write the QA checks first (row counts, unique IDs, nulls, unmapped keys), then the main query answering our approved business question. Show me the SQL and row counts before interpreting.
```

## 33–38 · Reviewer challenge → STOP 4

The bot tries to break each conclusion:
- Other explanations: mix shift, self-selection, seasonality, a logging change, a few large accounts.
- Traps: Simpson's paradox, join fan-out, orphan keys dropped by an inner join, A/B peeking or sample ratio mismatch.
- What cut, metric or missing data would flip the recommendation.

**Paste to start it:**
```text
Switch to adversarial reviewer. Try to break every conclusion, say what evidence would flip each answer, and wait for my approval of each challenge before building any chart or the readout.
```

## 38–45 · Charts and readout → STOP 5

- Use the `hub-charts` skill for every chart.
- One takeaway per chart, written as the title. Labeled axes, sample size in the subtitle.
- Fill `templates/analysis-brief.md` with approved findings only, in this order: answer, problem, method, 3–5 findings with numbers, one recommendation with a low / base / high range, limitations.
- If Yair has a deck or dashboard he likes, match its style. Ask whether he wants slides or a dashboard.

**Paste for charts:**
```text
The numbers are verified. Build the first chart in notebooks/04_visualizations.ipynb: one clear takeaway in the title, labeled axes, exact sample size/denominator in the subtitle, and no extra clutter.
```
**Paste for the summary:**
```text
Draft the executive summary from our verified findings only: problem definition, brief methodology, 3–5 findings with exact numbers (each linked to its query/script), key limitations, and one concrete recommendation. Label any unproven cause as a hypothesis.
```

## Any time

Approve:
```text
Approved, continue
```
Stop and reset:
```text
Stop. List only what you've done so far and what you assume. Wait for my instruction.
```
