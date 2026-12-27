# Runbook: 45-minute analysis, 45-minute readout

The one page to keep open during a case. The bot does the mechanical work and proposes. Yair approves every step that shapes the analysis.

| Min | Step | Output | Gate |
|---|---|---|---|
| 0–5 | Load, profile, mechanical cleaning | Quick brief, table map, `data/cleaned/` | Row changes only |
| 5–12 | Schema, grain, relationships | Column map, ERD, `DATA_CONTEXT.md` | **STOP 1** |
| 12–17 | Business question, assumptions, derived metrics | `ASSUMPTIONS.md`, metric table | **STOP 2**, then Build Metrics |
| 17–33 | One question at a time, plus QA | `sql/`, `notebooks/03_analysis.ipynb` | **STOP 3**, per question |
| 33–38 | Reviewer challenge | List of challenges and what would flip each answer | **STOP 4** |
| 38–45 | Charts, readout, Q&A prep | `notebooks/04_visualizations.ipynb`, 5-slide readout, prep card | **STOP 5**, final read |

At every stop the bot shows the proposal with its evidence (counts, sample rows, query), lists what is uncertain, and waits.

## Progress bar (every reply)

Print these lines at the top of every reply:

```text
Progress: [██░░░░░░] 2/8 · Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain (STOP 1) | ⬜ 4. Question & Metrics (STOP 2) | ⬜ 5. Analysis (STOP 3) | ⬜ 6. Reviewer Gate (STOP 4) | ⬜ 7. Visuals | ⬜ 8. Readout (STOP 5)
Questions: [x] Q1 Access friction | [>] Q2 Standing privilege | [ ] Q3 High-risk activity | [!] Q4 Prioritization — no cost data
Pacing (45m): Map & Clean: 8m · Metrics & Cuts: 7m · Q1..Qn: 18m · Reviewer + Charts: 7m · Readout & Q&A: 5m
```

- `[x]` answered with verified numbers · `[>]` working on it now · `[ ]` not answered yet · `[!]` not answerable from the data (1-line reason).
- Mark `[x]` only after a verified answer. Never skip a question silently.
- Until questions are numbered, print `Questions: not numbered yet`.
- If one question runs long while others are still `[ ]`, give a 1-line nudge and ask whether to lock what is done.

## 0–5 · Load and profile

```bash
python3 scripts/load_and_profile.py data/raw/<file>.csv --id-col <id_column>
```

- Check shape, types, nulls, exact duplicates and the unique ID.
- Allowed without asking: snake_case names and trimmed text.
- Anything else (exact duplicate rows, filling nulls, dropping rows, a dedup rule per ID) is proposed first. Once Yair approves dropping exact duplicates, rerun with `--drop-duplicates`.

Then show, in this order:

1. **Quick brief.** One plain line per file (name, what it is, rows × columns, or the document type). Then extract every question or deliverable and number them `Q1`, `Q2`, `Q3`, … with a 3–5 word label. Don't answer them yet. With no question file, say the questions get numbered at STOP 2.
2. **Table map.** One table per file, with rows × columns in the header. Define jargon on first use. Put Role on the map from the start.

| Column | Meaning | Role | Distinct | Rows per value | Values |
|---|---|---|---|---|---|
| `account_id` | Customer account | PK | 608 | 12 repeated | `A1001`, `A1002`, … |
| `signup_date` | Signup day | Date | 76 | Multiple | `2026-09-01 .. 2026-11-15` |
| `company_size` | Company size | Attribute | 3 | Multiple | `['SMB', 'Mid-Market', 'Enterprise']` |
| `cloud_provider` | Cloud | Attribute | 3 | Multiple | `['AWS', 'Azure', 'GCP']` |
| `plan_tier` | Plan | Attribute | 3 | Multiple | `['Trial', 'Pro', 'Enterprise']` |
| `email_domain` | Company domain | Attribute | 601 | Mostly unique | `acme.com`, `globex.io`, … |
| `seats_purchased` | Seats bought | Measure | 206 | Multiple | `5–500` |

**Values column**
- Segment / categorical, ≤ 15 distinct: the actual array, e.g. `['SMB', 'Mid-Market', 'Enterprise']`.
- Dates, measures, high-cardinality: min–max (`2026-09-01 .. 2026-11-15`, `5–500`) or 2–3 sample values.
- Role is PK / FK / attribute / measure / date.

3. **Clean now.** True data bugs only: exact duplicates, corrupt rows, broken dates or types, impossible values. Issue, evidence with a count, suggested fix. Ask before changing data.
4. **Notes for later.** One-line bullets on metric and domain choices (blank optional columns, internal rows, which ID to group by). No approval needed now. Come back to the ones that matter after STOP 2.
5. **Trap scan.** Check the Interview Trap Radar in `BASE_CASES.md`. Flag only traps this data actually triggers: partial period / MTD tail, billing-cycle mix (monthly vs. annual), immature cohorts, test / refund / FX rows. One line each, with the count.

**Paste to start:**
```text
These are the files, help with the analysis.
```

## 5–12 · Schema and grain → STOP 1

The bot shows four things:
1. **Column roles**, already on the table map: PK / FK / attribute / measure / date, and confidence.
2. **Entities and grain:** entity, source table, "one row = ...", candidate key, evidence.
3. **Proposed ERD** in Mermaid, marked as proposed. List `PK` and `FK` inside each entity. Label every arrow with the join expression, including table and column names.

```mermaid
erDiagram
    ACCOUNTS {
        string account_id PK
    }
    EVENTS {
        string event_id PK
        string account_id FK
    }
    ACCOUNTS ||--o{ EVENTS : "ON accounts.account_id = events.account_id (proposed 1:N)"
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
- Go back to the notes for later that affect this question.
- Agree on 2–4 targeted questions. No analysis query runs before sign-off.
- If Step 1 had no question file, number the agreed questions `Q1`, `Q2`, … now. If Step 1 already numbered them, keep those IDs.

**Paste to lock it:**
```text
Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
```

## Build Metrics & Segments (before any analysis query)

After Clean and STOP 2, before Analysis. No analysis query runs until this table is approved.

Propose only the derived columns this dataset needs:

| Column | Kind | Formula |
|---|---|---|
| `customer_type` | Dimension | `New` if first activity is in the window, else `Existing` |
| `is_partial_period` | Flag | `max(date)` is before the period end |
| `is_matured` | Flag | `signup_date <= max_date - window` |
| `mrr` | Metric | `annual_amount / 12` when billing is annual |
| Activation | Metric | numerator ÷ denominator, with the window |
| Adoption | Metric | numerator ÷ denominator, with the window |
| Retention | Metric | numerator ÷ denominator, with the window |
| Guardrails | Metric | numerator ÷ denominator, with the window |

Yair approves, edits, or adds columns. Write the locked formulas into `ASSUMPTIONS.md`. Every `Q1..Qn` uses these same definitions.

**Paste to lock metrics:**
```text
Propose the derived columns and metric formulas for this case. Wait for my approval before running any analysis query.
```

## 17–33 · Analysis and QA → STOP 3

- Analysis is **one question per turn**: `Q1`, then `Q2`, then `Q3`. Never dump every question in one wall of text.
- For the current question (`[>] Qk`):
  1. Propose the exact cut, segment and metric.
  2. Run it. Present the short story and one self-explaining chart.
  3. Stop and ask: *"Lock Qk as `[x]` and move to Q(k+1), or slice it another way?"*
- Run only the agreed questions. Every number comes from a saved query or script.
- Map each finding to `Q1..Qn`. A question stays `[ ]` or `[>]` until its answer is verified. If the data cannot answer it, mark `[!]` with a 1-line reason.
- Look up the matching trap in `BASE_CASES.md`, then run `standards/QA_GATE.md`.
- Present results as a short story: what changed, how it did vs. the comparison, better or worse by X, what broke when challenged by segment, what to do. Every number keeps its source. Mark unproven causes *hypothesis*.
- Show one self-explaining graph per point: metric, dimension, highlight, section labels, what we learn.
- Run the `analysis-reviewer` agent on the draft and fix what it finds before showing Yair.

**Paste to move to SQL:**
```text
Approved. Move to SQL: write the QA checks first (row counts, unique IDs, nulls, unmapped keys), then the main query answering our approved business question. Show me the SQL and row counts before interpreting.
```

## 33–38 · Reviewer challenge → STOP 4

The bot tries to break each conclusion:
- Other explanations: mix shift, self-selection, seasonality, a logging change, a few large accounts.
- Traps: Simpson's paradox, join fan-out, orphan keys dropped by an inner join, A/B peeking or sample ratio mismatch.
- Analytical traps from the Interview Trap Radar: New vs. Existing split, Account vs. ARR weighting, matured cohorts, median vs. mean, zero-activity rows.
- What cut, metric or missing data would flip the recommendation.
- After the review, one line Yair can say out loud: *"What I caught & adjusted: …"*

**Paste to start it:**
```text
Switch to adversarial reviewer. Try to break every conclusion, say what evidence would flip each answer, and wait for my approval of each challenge before building any chart or the readout.
```

## 38–45 · Charts and readout → STOP 5

- **Pre-readout gate.** List `Q1..Qn`. Confirm zero `[ ]` remain. Each question is `[x]` with verified numbers, or `[!]` with a 1-line reason. Do not start the readout while any question is still `[ ]`.
- Use the `hub-charts` skill for every chart. Match the chart to the insight; vary types across the deck.
- One takeaway per chart, written as the title. Metric, dimension, highlight, section labels and lesson on the chart; sample size in the footer.
- Fill the 5 slides in `templates/PRESENTATION_TEMPLATE.md` with approved findings only. For a written summary instead, use `templates/analysis-brief.md`.
- **Visual-first.** Findings and Recommendation slides each need a chart or diagram.
- **Text cap.** Zero prose paragraphs. Max 3–4 short bullets (≤ 10 words) or a compact table (max 5 rows, 2–5 word cells). Caveats: max 3 one-liners.
- Slide 5 pairs a visual (Impact × Effort 2×2 or `waterfall`) with a short action / rollout table.
- Never show a blended average without the segment cut when segments disagree.
- If Yair has a deck or dashboard he likes, match its style. Ask whether he wants slides or a dashboard.

**Paste for charts:**
```text
The numbers are verified. Build the first chart in notebooks/04_visualizations.ipynb with hub-charts: match the chart type to the insight, one clear takeaway in the title, metric and dimension written on the chart, the key point highlighted, each section labeled, a "What we learn" line, sample size in the footer.
```
**Paste for the readout:**
```text
Draft the 5-slide executive readout from templates/PRESENTATION_TEMPLATE.md using approved findings only. Answer first. Visual-first: a hub-charts chart on every Findings and Recommendation slide. Journey as a funnel with step CVR, a mandatory segmentation heatmap, and a Slide 5 visual next to a short action table. Zero prose paragraphs. Max 3–4 short bullets or a compact table. Caveats as 3 one-liners. Label any unproven cause as a hypothesis.
```
**Paste for a written summary:**
```text
Draft the executive summary from our verified findings only: problem definition, brief methodology, 3–5 findings with exact numbers (each linked to its query/script), key limitations, and one concrete recommendation. Label any unproven cause as a hypothesis.
```

## After the readout · Speaker & Q&A Prep Card

After the 5 slides, not as a 6th slide:

- **30-second opening pitch:** headline answer, why it matters, recommendation.
- **5 tough follow-ups** tailored to the findings (seasonality, ARR vs. account weighting, excluded rows, how to test the recommendation, biggest risk). Each gets a 2-sentence answer with verified numbers.

**Paste for the prep card:**
```text
After the 5-slide readout, write the Speaker & Q&A Prep Card: a 30-second opening pitch, then 5 tough interviewer follow-ups tailored to these findings, each with a 2-sentence answer backed by verified numbers.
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
