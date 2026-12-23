# START_PROMPT: Apono practice session

## How to use
1. Open Claude Code in the `analytics-hub` repo root (so it loads `CLAUDE.md`).
2. The CSV is not in git. On a fresh clone, rebuild it into `practice/apono-mock-case/data/` with the script in `SOURCE.md` before starting the timer.
3. Start the 45-minute timer, then paste the prompt below.

## Prompt
```text
These are the files (`practice/apono-mock-case/INTERVIEW_TASK.md` and `practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv`), help with the analysis.
```
`CLAUDE.md` and `RUNBOOK.md` take it from there and stop at STOP 1. Read `SOURCE.md` for column definitions only.

The prompts for each stop are in `RUNBOOK.md`.

## Where `CLAUDE.md` is not loaded (claude.ai)
Attach `CLAUDE.md`, `RUNBOOK.md`, the task and the data, then paste:
```text
This is an analytics interview practice session. Follow the attached CLAUDE.md and RUNBOOK.md exactly. Start with the quick brief and table map, stop at STOP 1, and wait for my approval.
```
