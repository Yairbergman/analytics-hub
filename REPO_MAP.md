# Repository Map — `analytics-hub` (30-Second Index)

## 45-Minute Interview Run Order

```mermaid
flowchart LR
    A["1. Profile<br/>scripts/load_and_profile.py<br/>01_data_profile.ipynb"] --> B["2. Clean<br/>02_cleaning.ipynb<br/>data/cleaned/"]
    B --> C["3. ERD Gate (STOP)<br/>WORKFLOW.md<br/>DATA_CONTEXT.md"]
    C --> D["4. Business Question (STOP)<br/>README.md<br/>ASSUMPTIONS.md"]
    D --> E["5. SQL & Analysis<br/>sql/sample_queries.sql<br/>03_analysis.ipynb<br/>BASE_CASES.md"]
    E --> F["6. Viz<br/>04_visualizations.ipynb"]
    F --> G["7. Reviewer Gate (STOP)<br/>WORKFLOW.md<br/>standards/QA_GATE.md"]
    G --> H["8. Readout<br/>README.md<br/>templates/analysis-brief.md"]
```

---

## Folder & File Index

```text
analytics-hub/
├── REPO_MAP.md                 # This 30-second visual index & run order
├── README.md                   # 10-second project summary (question, method, findings, how to run)
├── WORKFLOW.md                 # 45-min human-in-the-loop runbook (ERD, Question & Reviewer gates)
├── CLAUDE.md                   # Agent guardrails & mandatory approval-gate rules
├── CLAUDE_COMMANDS.md          # Copy-paste interview prompts (open, approve, transition, stop)
├── DATA_CONTEXT.md             # Fill-once-per-dataset sheet (tables, grain, keys, metrics, gotchas)
├── ASSUMPTIONS.md              # Upfront assumptions, population, hypotheses & low/base/high ranges
├── BASE_CASES.md               # 13 pre-solved data & analytics playbooks (under 5 lines each)
├── .gitignore                  # Keeps raw CSVs, caches, secrets & venvs out of Git
│
├── data/
│   ├── README.md               # Raw data stays out of Git unless permitted
│   ├── raw/                    # Drop raw interview CSVs here (gitignored, .gitkeep tracked)
│   └── cleaned/                # Cleaned CSV outputs from scripts/notebooks (.gitkeep tracked)
│
├── scripts/
│   └── load_and_profile.py     # CLI profiler (shape, dtypes, nulls, dupes, ID check) → data/cleaned/
│
├── notebooks/
│   ├── 01_data_profile.ipynb   # Step 1: Initial dataset profile
│   ├── 02_cleaning.ipynb       # Step 2: Transparent cleaning & row-count checks
│   ├── 03_analysis.ipynb       # Step 5: Targeted analysis tied to approved business question
│   └── 04_visualizations.ipynb # Step 6: Clean single-takeaway charts
│
├── sql/
│   └── sample_queries.sql      # QA checks, ROW_NUMBER() dedup, zero-order LEFT JOIN
│
├── standards/
│   └── QA_GATE.md              # Pre-share QA checklist (fan-out, denominator, raw reconciliation)
│
├── playbooks/
│   └── sql-qa-checks.sql       # Extended SQL QA & zero-sum / cleanup patterns
│
├── templates/
│   ├── PRESENTATION_TEMPLATE.md # 5-slide zero-fluff executive readout blueprint
│   ├── analysis-brief.md       # Answer-first executive readout template
│   ├── eda-starter.py          # DuckDB + pandas EDA starter script
│   └── metric-view-spec.md     # Databricks metric view spec & QA checklist
│
├── context/
│   └── DATA_CONTEXT.template.md# Reference Databricks data-context template
│
├── analyses/                   # Dated analysis folders (YYYY-MM-DD-topic/)
├── my-skills/                  # Yair's custom personal skills (separate from vendor/)
└── vendor/
    ├── UPSTREAM.md             # Attribution & update steps for Nimrod Fisher's skills
    └── data-analytics-skills/  # Vendored nimrodfisher/data-analytics-skills (26 skills, 8 cmds)
```
