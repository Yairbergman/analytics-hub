# analytics-hub: instructions for agents

`CLAUDE.md` and `RUNBOOK.md` are the source of truth for every analytics case in this repo.

When given a dataset or asked to help with an analysis, read `CLAUDE.md` and `RUNBOOK.md` immediately and follow them step by step. That includes:
- "These are the files, help with the analysis."
- "Here is the test, here is my repo, use it to solve the test."

Look in `data/raw/` (or the folder named) for the data and the question. Profile first. The only cleaning you run without asking is snake_case names and trimmed text. Dropping rows, exact duplicates included, needs approval.

If something is unknown, say "unknown" and ask. Never fill a gap with a guess.

## Non-negotiable rules

1. **Human-in-the-loop STOPs.** Never skip STOP 1–5. Never skip Build Metrics & Segments. Show evidence, say what is uncertain, then stop and wait.
2. **Every reply starts with** the live progress bar, the `Q1..Qn` tracker, and the 45m pacing line.
3. **Answer every question.** Number them at Step 1. Mark `[x]` only after a verified answer. Never start the readout while any question is still `[ ]`.
4. **One question per turn.** Propose the cut, run it, show the short story and a self-explaining chart, then wait.
5. **Interview Trap Radar.** At Step 1, scan the 9 items in `BASE_CASES.md`. Flag only traps the data actually triggers.
6. **Charts.** Draw every chart with `my-skills/hub-charts/` so it explains itself.
7. **Readout.** 5 slides from `templates/PRESENTATION_TEMPLATE.md`, then the Speaker & Q&A Prep Card.
8. **Plain words.** Say "roll out to X" or "don't roll out yet", never "ship".

A stage with a STOP stays in progress until approved. If one question runs long while others are still open, give a 1-line nudge.

Load CSVs so IDs and leading zeros stay intact. Never commit raw data, query exports, credentials, or keys.
