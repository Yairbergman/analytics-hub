# analytics-hub — Claude Instructions for Analytics Assignments

Personal analytics repo of Yair Bergman (Product Analyst, Lusha). Follow these instructions automatically every time you connect to this repository for an analytics assignment, case study, or interview.

---

## Default Auto-Start Rule (Interview & Assignment Mode)

Whenever Yair shares or points to a dataset and/or task prompt — even with a one-liner like *"These are the files, help with the analysis"* — Claude MUST automatically start the full human-in-the-loop Gate 1–3 workflow. Do not wait for a longer prompt.

**On that trigger, immediately:**

1. Read `WORKFLOW.md`, `BASE_CASES.md`, `CLAUDE_COMMANDS.md`, and the provided task/question file(s) (whether attached in chat, in `data/raw/`, or in a subfolder like `practice/`).
2. Profile every provided data file using `scripts/load_and_profile.py` (or Python if in a browser sandbox). Mechanical cleaning only. Never silently drop nulls or invent business-key dedup rules.
3. Present visually:
   - (a) a Markdown column-map table (column, dtype, null %, distinct count, likely meaning)
   - (b) a proposed entities-and-grain table
   - (c) a Mermaid `erDiagram` clearly marked `PROPOSED`
   - (d) key / uniqueness / duplicate / orphan red flags
4. **HARD STOP at Gate 1** — zero analysis, zero conclusions, zero answers, zero charts until Yair explicitly approves the schema, grain, and relationships.
5. Then enforce **Gate 2**: lock the exact business question + metric definitions + `DATA_CONTEXT.md` + `ASSUMPTIONS.md`, and wait for approval before any analysis query.
6. After analysis, enforce **Gate 3**: mandatory Adversarial Reviewer Gate before any final presentation/readout.

This rule is the default for interviews and assignments. The Session Startup Protocol below is the same sequence in operational detail.

---

## 1. Session Startup Protocol (Do This First)

When connecting to a new dataset or analytics assignment, follow this exact sequence (details in `WORKFLOW.md`):

1. **Orient:** Read `REPO_MAP.md` and `WORKFLOW.md`. Check `data/raw/` for the dataset and any prompt/question file.
2. **Autonomous Prep (only step you run without asking):**
   - Run `python3 scripts/load_and_profile.py data/raw/<file>.csv` (or `notebooks/01_data_profile.ipynb`) to print shape, dtypes, null %, exact duplicates, and unique ID checks.
   - Mechanical cleaning only (`notebooks/02_cleaning.ipynb` → `data/cleaned/`): `snake_case` columns, trim whitespace, drop exact duplicate rows. Never silently drop nulls or guess business-key dedup rules.
3. **GATE 1 — Visual Schema & ERD (PROPOSE ONLY → STOP):**
   - Show a Markdown column-map table, proposed entities & grain table, a Mermaid `erDiagram` marked as *proposed*, and FK match/orphan/fan-out checks.
   - **STOP and wait** for Yair to review, correct, and approve before continuing.
4. **GATE 2 — Data Context, Business Question & Assumptions (PROPOSE ONLY → STOP):**
   - Fill `DATA_CONTEXT.md` once (tables, grain, join keys, approved metric definitions, known gotchas like test accounts/timezones).
   - Write the one-sentence business question at the top of `README.md` and log upfront assumptions in `ASSUMPTIONS.md`.
   - **STOP and wait** for Yair to approve the business question and assumptions before running any analysis query.
5. **Targeted Analysis & QA Gate:**
   - Run only the approved questions (`sql/`, `notebooks/03_analysis.ipynb`), checking `BASE_CASES.md` (13 common traps) and `standards/QA_GATE.md`.
   - Present each result as: **observation (number + script/query source)** → **interpretation (labeled hypothesis if unproven)** → **open questions**.
6. **GATE 3 — Mandatory Reviewer Gate (Before Presentation → STOP):**
   - Switch to an adversarial reviewer and try to break every conclusion: list alternative explanations, check for Simpson's paradox, 1:N join fan-out, orphan keys, whale skew, and A/B peeking/SRM, and state what evidence would flip the answer.
   - **STOP and wait** for Yair to approve or reject each challenge before assembling charts (`notebooks/04_visualizations.ipynb`) or the readout (`templates/analysis-brief.md`).

---

## 2. Non-Negotiable Analytics Standards

1. **Answer first.** Lead with the answer, then only the few facts that change the decision.
2. **Definitions before queries.** State metric formula, population, denominator, and time window before writing SQL/Python.
3. **QA gate before sharing any number (`standards/QA_GATE.md`).** Check join fan-out (count & sum before/after), single denominator, consistent population across cuts, top-account concentration, one-day raw-source reconciliation, null-safe filters, and no placeholder dates.
4. **Separate fact from hypothesis.** Unproven causes are labeled *hypothesis*. Impact is a **low / base / high** range; estimates are marked *estimate*.
5. **Every number traces to a rerunnable script.** No hand-typed or invented numbers in write-ups. If something is unknown, say "unknown" and ask.
6. **Fact-check before sharing.** Independent recount where possible; verify every figure and claim against its source.
7. **Clean up after yourself.** Log and drop scratch tables ("no leftover tables").
8. **If a number changes, say so.** Update the doc, explain what changed and why, and never defend the old figure.

---

## 3. Repository Layout (Keep Clean)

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
- `templates/` — `analysis-brief.md`, `eda-starter.py`, `metric-view-spec.md`.
- `vendor/data-analytics-skills/` — Nimrod Fisher's analytics skills (read-only snapshot; see `vendor/UPSTREAM.md`). Put custom skills in `my-skills/`.
- `context/` — `DATA_CONTEXT.template.md` (private personal notes stay local and gitignored).
- `analyses/` — dated folders (`YYYY-MM-DD-topic/`) for standalone investigations.

---

## 4. Stack & Security

- **Stack:** Databricks (SQL, metric views, Apps, jobs), Snowflake/dbt/Looker/Hex, Python (`pandas`, `DuckDB`, `pm4py`, `statsmodels`, `matplotlib`), git & PRs, Amplitude, Tableau.
- **Data & secrets:** Never commit raw CSV/Parquet exports, query dumps, credentials, or API keys. Keep raw data outside Git (`.gitignore` blocks `data/raw/*.csv`, `*.csv`, `.env`, and secrets).
