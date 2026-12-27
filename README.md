# analytics-hub

A kit for running an analytics case with Claude in 45 minutes: a runbook with approval stops, a profiler, QA checks and 26 analysis skills.

## Start a case

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

1. Put the data file in `data/raw/`. It is never committed.
2. Open Claude Code in this folder and accept the trust prompt, so the skills and the SQL guard load.
3. Open [`RUNBOOK.md`](RUNBOOK.md) and paste the first prompt.

Do the setup before the clock starts.

**On another computer / browser AI:** `git clone https://github.com/Yairbergman/analytics-hub.git` (no GitHub login required; the repo is public). For ChatGPT, Claude.ai, or Gemini, open [`PROMPT.md`](PROMPT.md) and paste it with the test files.

## What is where

| Need | File |
|---|---|
| Steps, timing, prompts to paste | [`RUNBOOK.md`](RUNBOOK.md) |
| Rules Claude follows | [`CLAUDE.md`](CLAUDE.md) |
| Auto-loaded rules for Cursor / Codex | [`AGENTS.md`](AGENTS.md) |
| Standalone copy-paste prompt for any browser AI | [`PROMPT.md`](PROMPT.md) |
| Fill in per case | [`DATA_CONTEXT.md`](DATA_CONTEXT.md), [`ASSUMPTIONS.md`](ASSUMPTIONS.md) |
| Fix for a common data trap | [`BASE_CASES.md`](BASE_CASES.md) |
| Checks before sharing a number | [`standards/QA_GATE.md`](standards/QA_GATE.md) |
| Profile and clean a CSV | [`scripts/load_and_profile.py`](scripts/load_and_profile.py) |
| Grain, concentration and join checks | [`templates/eda-starter.py`](templates/eda-starter.py) |
| SQL patterns and QA queries | [`sql/`](sql/sample_queries.sql), [`playbooks/`](playbooks/sql-qa-checks.sql) |
| Notebooks, in order | [`notebooks/`](notebooks/) |
| Chart style and examples | [`my-skills/hub-charts/`](my-skills/hub-charts/SKILL.md) |
| 5-slide visual readout | [`templates/PRESENTATION_TEMPLATE.md`](templates/PRESENTATION_TEMPLATE.md) |
| Written summary | [`templates/analysis-brief.md`](templates/analysis-brief.md) |
| Finished work, one folder each | [`analyses/`](analyses/README.md) |

## Skills

The skills come from [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) (MIT), pinned in [`vendor/UPSTREAM.md`](vendor/UPSTREAM.md) and linked into `.claude/`. After updating them or adding one to `my-skills/`, run:

```bash
./scripts/link_skills.sh
```
