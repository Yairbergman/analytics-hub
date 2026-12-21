# Analytics Interview Case

## Business Question
_<State the business question in one sentence, e.g. "Which customer segment drives churn, and what is the impact of fixing it?">_

## Dataset
_<Describe the dataset: source, what one row represents (grain), key columns, time range, number of rows.>_

## Tools Used
Python · pandas · Jupyter · SQL (DuckDB / Postgres / Databricks) · matplotlib

## Method
1. **Profile** (`notebooks/01_data_profile.ipynb`): shape, dtypes, nulls, duplicates, unique ID / grain, distributions.
2. **Clean** (`notebooks/02_cleaning.ipynb`): snake_case columns, trim text, handle nulls and duplicates explicitly, verify row counts and grain, save to `data/cleaned/`.
3. **Analyze** (`notebooks/03_analysis.ipynb`): headline metrics, segment breakdowns, top-account concentration, low / base / high impact range.
4. **Visualize** (`notebooks/04_visualizations.ipynb`): one takeaway per chart, exported for the presentation.

Assumptions are stated upfront in [`ASSUMPTIONS.md`](ASSUMPTIONS.md).

## Key Findings
1. **_<Finding 1, answer first>_**: _<supporting number>_.
2. **_<Finding 2>_**: _<supporting number>_.
3. **_<Finding 3>_**: _<supporting number>_.

## Limitations
- _<e.g. short time window / missing fields>_.
- _<e.g. correlation vs. causation; hypotheses still to validate>_.

## How to Run
```bash
pip install pandas matplotlib jupyter

# 1. Put the raw file in data/raw/, then profile and save a cleaned copy
python3 scripts/load_and_profile.py data/raw/dataset.csv --id-col <id_column>

# 2. Run the notebooks in order
jupyter notebook notebooks/
# or non-interactively:
jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb
```

SQL QA checks, dedup and join patterns: [`sql/sample_queries.sql`](sql/sample_queries.sql).

---

## About this repo (analytics-hub)

Yair Bergman's personal analytics repo: standards, context, templates, playbooks and analysis folders, plus a vendored copy of Nimrod Fisher's `data-analytics-skills`.

- [`standards/QA_GATE.md`](standards/QA_GATE.md): pre-share QA checklist
- [`vendor/data-analytics-skills/`](vendor/data-analytics-skills/): Nimrod Fisher's skills (see `vendor/UPSTREAM.md` for updates)
- [`playbooks/`](playbooks/sql-qa-checks.sql): reusable SQL QA checks
- [`templates/`](templates/): analysis brief, EDA starter, metric view spec
- [`context/`](context/): background and `DATA_CONTEXT` template
- [`CLAUDE.md`](CLAUDE.md): agent instructions and QA rules
- [`analyses/`](analyses/README.md): `YYYY-MM-DD-topic/` folder convention

### Push to a new private GitHub repo

```bash
git remote add origin <url>
git push -u origin main
```
