# analytics-hub — Claude Instructions for Analytics Assignments

Personal analytics repo of Yair Bergman (Product Analyst, Lusha). Follow these instructions automatically every time you connect to this repository for an analytics assignment, case study, or interview.

---

## Visible Step Progress Bar (EVERY reply)

Print this compact **Progress Bar** at the top of **every single message** in the session so Yair always knows where he is in the 45-minute flow. Update it as stages complete. Do not skip it on short replies, approvals, or stop-gate waits.

Exact 8 stages:

1. `Data Mapping`
2. `Data Cleanup`
3. `ERD & Grain Gate` (STOP)
4. `Business Question & Metrics` (STOP)
5. `Targeted Analysis`
6. `Visuals`
7. `Reviewer Gate` (STOP)
8. `Executive Readout`

Template (copy this layout; fill the bar and markers for the current stage):

```text
Progress: [██░░░░░░] 2/8 — Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain Gate | ⬜ 4. Question & Metrics | ⬜ 5. Analysis | ⬜ 6. Visuals | ⬜ 7. Reviewer Gate | ⬜ 8. Readout
```

Markers: `✅` completed, `🔄` current, `⬜` not started. Fill one `█` per completed stage (8 blocks total). After a STOP gate, keep the current stage at `🔄` until Yair approves.

---

## Default Auto-Start Rule (Interview & Assignment Mode)

Whenever Yair shares or points to a dataset and/or task prompt — even with a one-liner like *"These are the files, help with the analysis"* — Claude MUST automatically start the full human-in-the-loop Gate 1–3 workflow. Do not wait for a longer prompt.

**On that trigger, immediately:**

1. Read `WORKFLOW.md`, `BASE_CASES.md`, `CLAUDE_COMMANDS.md`, and the provided task/question file(s) (whether attached in chat, in `data/raw/`, or in a subfolder like `practice/`).
2. Profile every provided data file using `scripts/load_and_profile.py` (or Python if in a browser sandbox). Mechanical cleaning only. Never silently drop nulls or invent business-key dedup rules.
3. Present visually, **Table Map first**:
   - (a) one clean Markdown **Table Map per source table/file** (row count & column count in the header), with `Column`, `Plain-English Meaning`, `Type`, `Null %`, `Distinct`, and `Unique or Multiple Rows?`
   - (b) an **Issues & Proposed Action Items** table for every data-quality flag
   - (c) a proposed entities-and-grain table
   - (d) a Mermaid `erDiagram` clearly marked `PROPOSED`
   - (e) key / uniqueness / duplicate / orphan red flags
4. **HARD STOP at Gate 1** — zero analysis, zero conclusions, zero answers, zero charts until Yair explicitly approves the schema, grain, and relationships.
5. Then enforce **Gate 2**: lock the exact business question + metric definitions + `DATA_CONTEXT.md` + `ASSUMPTIONS.md`, and wait for approval before any analysis query.
6. After analysis, build visuals from approved findings, then enforce **Gate 3**: mandatory Adversarial Reviewer Gate before any final presentation/readout.

This rule is the default for interviews and assignments. The Session Startup Protocol below is the same sequence in operational detail.

---

## 1. Session Startup Protocol (Do This First)

When connecting to a new dataset or analytics assignment, follow this exact sequence (details in `WORKFLOW.md`):

1. **Orient:** Read `REPO_MAP.md` and `WORKFLOW.md`. Check `data/raw/` for the dataset and any prompt/question file.
2. **Autonomous Prep (only step you run without asking):**
   - Run `python3 scripts/load_and_profile.py data/raw/<file>.csv` (or `notebooks/01_data_profile.ipynb`) to print shape, dtypes, null %, exact duplicates, and unique ID checks.
   - Mechanical cleaning only (`notebooks/02_cleaning.ipynb` → `data/cleaned/`): `snake_case` columns, trim whitespace, drop exact duplicate rows. Never silently drop nulls or guess business-key dedup rules.
3. **GATE 1 — Visual Schema & ERD (PROPOSE ONLY → STOP):**
   - Show the **Table Map first** (one Markdown table per source table/file), then proposed entities & grain, a Mermaid `erDiagram` marked as *proposed*, FK match/orphan/fan-out checks, and the **Issues & Proposed Action Items** table.
   - Define every domain/cloud term in plain English on first use (example: `Principal` = "the actor/who: human user, role, or service making the call").
   - **STOP and wait** for Yair to review, correct, and approve before continuing.
4. **GATE 2 — Data Context, Business Question & Assumptions (PROPOSE ONLY → STOP):**
   - Fill `DATA_CONTEXT.md` once (tables, grain, join keys, approved metric definitions, known gotchas like test accounts/timezones).
   - Write the one-sentence business question at the top of `README.md` and log upfront assumptions in `ASSUMPTIONS.md`.
   - **STOP and wait** for Yair to approve the business question and assumptions before running any analysis query.
5. **Targeted Analysis & QA Gate:**
   - Run only the approved questions (`sql/`, `notebooks/03_analysis.ipynb`), checking `BASE_CASES.md` (13 common traps) and `standards/QA_GATE.md`.
   - Present each result as: **observation (number + script/query source)** → **interpretation (labeled hypothesis if unproven)** → **open questions**.
6. **Visuals:**
   - Build charts in `notebooks/04_visualizations.ipynb` from approved findings only: one takeaway per chart, takeaway as title, labeled axes.
7. **GATE 3 — Mandatory Reviewer Gate (Before Readout → STOP):**
   - Switch to an adversarial reviewer and try to break every conclusion: list alternative explanations, check for Simpson's paradox, 1:N join fan-out, orphan keys, whale skew, and A/B peeking/SRM, and state what evidence would flip the answer.
   - **STOP and wait** for Yair to approve or reject each challenge before the executive readout (`templates/PRESENTATION_TEMPLATE.md`).
8. **Executive Readout:**
   - Follow `templates/PRESENTATION_TEMPLATE.md` exactly. Build every final readout as the **5-slide** structure: (1) Executive Summary, answer first; (2) Product Journey Flowchart with step-to-step CVR on every arrow + stage table; (3) Metric Definitions & Hard Guardrails table covering Activation, Adoption, Retention, Efficiency / North Star, and Risks & Hard Guardrails; (4) Findings & Segmentation with a **mandatory segmentation cut**; (5) Prioritized Recommendation, Rollout Plan & Caveats.
   - **Zero fluff:** findings only — no filler paragraphs, no methodology essays, no meta-commentary. 1 chart = 1 crisp headline takeaway with exact numbers. Max 1–2 short lines per card/slide. Define domain/cloud jargon in plain English on first use.
   - Assemble from approved findings only. Label unproven causes as *hypothesis*. Never show a blended average without the segment cut when segments diverge.

---

## 2. Table Map First (Gate 1 / Data Mapping)

At Step 1 (`Data Mapping`) and again at Gate 1, show a **Table Map** first: one clean Markdown table **per source table/file**. Put the row count and column count in the table header.

Required columns:

| Column | Plain-English Meaning | Type | Null % | Distinct | Unique or Multiple Rows? |
|---|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _..._ | `Unique (1:1)` or `Multiple rows (1:N)` |

Rules:

- **Never use unexplained domain/cloud jargon.** Always define terms on first use. Example: `Principal` = "the actor/who: human user, role, or service making the call".
- `Unique or Multiple Rows?` must be scannable in 2 seconds:
  - **`Unique (1:1)`** — one value per row, candidate primary key.
  - **`Multiple rows (1:N)`** — repeats across rows, e.g. `12 distinct / 17,916 rows`.
- Every figure in the Table Map comes from the profile script or a rerunnable check. If a meaning is unknown, write "unknown" and ask.

Example header: `### Table Map — flaws_cloudtrail_2019-03.csv (17,916 rows × 23 columns)`

---

## 3. Issues & Proposed Action Items (every data-quality flag)

Whenever you flag a data-quality issue (duplicates, nulls, orphan keys, type mismatches, timezone issues, outliers, etc.), do **not** only report the symptom. Present this compact table:

| Issue | Evidence (exact count/%) | Suggested Action Item (with options if ambiguous) | Needs Approval? |
|---|---|---|---|
| _..._ | _..._ | _..._ | Yes / No |

Rules:

- Evidence is an exact count or percent from a rerunnable script. No hand-typed numbers.
- If the fix is ambiguous, list the options in `Suggested Action Item`.
- Mechanical cleaning (`snake_case`, trim whitespace) may run without a business-rule decision.
- **Do not apply business-rule fixes** (deduping on a business key, dropping rows, filling nulls, excluding accounts) until Yair approves which action item to take.

---

## 4. Non-Negotiable Analytics Standards

1. **Answer first.** Lead with the answer, then only the few facts that change the decision. The Progress Bar still comes first on every reply.
2. **Definitions before queries.** State metric formula, population, denominator, and time window before writing SQL/Python.
3. **QA gate before sharing any number (`standards/QA_GATE.md`).** Check join fan-out (count & sum before/after), single denominator, consistent population across cuts, top-account concentration, one-day raw-source reconciliation, null-safe filters, and no placeholder dates.
4. **Separate fact from hypothesis.** Unproven causes are labeled *hypothesis*. Impact is a **low / base / high** range; estimates are marked *estimate*.
5. **Every number traces to a rerunnable script.** No hand-typed or invented numbers in write-ups. If something is unknown, say "unknown" and ask.
6. **Fact-check before sharing.** Independent recount where possible; verify every figure and claim against its source.
7. **Clean up after yourself.** Log and drop scratch tables ("no leftover tables").
8. **If a number changes, say so.** Update the doc, explain what changed and why, and never defend the old figure.

---

## 5. Repository Layout (Keep Clean)

- `REPO_MAP.md` — 30-second visual index & 45-minute run order.
- `WORKFLOW.md` — step-by-step human-in-the-loop runbook with STOP gates.
- `CLAUDE_COMMANDS.md` — copy-paste prompts for opening, approving, transitioning, and stopping.
- `DATA_CONTEXT.md` — fill-once-per-dataset sheet (tables, grain, join keys, metrics, gotchas).
- `ASSUMPTIONS.md` — upfront assumptions, population, hypotheses, and impact ranges.
- `BASE_CASES.md` — 13 pre-solved playbooks (missing values, dupes, fan-out, orphan keys, Simpson's paradox, A/B tests, root-cause, funnels, etc.).
- `data/raw/` & `data/cleaned/` — raw inputs (gitignored) and cleaned outputs.
- `scripts/load_and_profile.py` — CLI profiler & mechanical cleaner.
- `notebooks/` — numbered `01_data_profile` → `02_cleaning` → `03_analysis` → `04_visualizations`.
- `sql/sample_queries.sql` & `playbooks/sql-qa-checks.sql` — reusable SQL QA, dedup, and join patterns.
- `standards/QA_GATE.md` — mandatory pre-share QA checklist.
- `templates/` — `PRESENTATION_TEMPLATE.md`, `analysis-brief.md`, `eda-starter.py`, `metric-view-spec.md`.
- `vendor/data-analytics-skills/` — Nimrod Fisher's analytics skills (read-only snapshot; see `vendor/UPSTREAM.md`). Put custom skills in `my-skills/`.
- `context/` — `DATA_CONTEXT.template.md` (private personal notes stay local and gitignored).
- `analyses/` — dated folders (`YYYY-MM-DD-topic/`) for standalone investigations.

---

## 6. Stack & Security

- **Stack:** Databricks (SQL, metric views, Apps, jobs), Snowflake/dbt/Looker/Hex, Python (`pandas`, `DuckDB`, `pm4py`, `statsmodels`, `matplotlib`), git & PRs, Amplitude, Tableau.
- **Data & secrets:** Never commit raw CSV/Parquet exports, query dumps, credentials, or API keys. Keep raw data outside Git (`.gitignore` blocks `data/raw/*.csv`, `*.csv`, `.env`, and secrets).
