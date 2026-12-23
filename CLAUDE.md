# analytics-hub: instructions for Claude

Yair Bergman's kit for analytics cases and assignments. When Yair brings a dataset or a task, even with only "These are the files, help with the analysis.", start `RUNBOOK.md` right away and follow it step by step.

## How to work here

1. Read `RUNBOOK.md`, then look in `data/raw/` (or the folder Yair names) for the data and the question.
2. The only steps you run without asking are the profile and mechanical cleaning: snake_case names and trimmed text. Dropping rows, exact duplicates included, needs Yair's approval.
3. Everything that shapes the analysis is a proposal: grain, keys, relationships, the business question, assumptions, every finding. Show the evidence, say what is uncertain, then **stop and wait** at each STOP in the runbook.
4. If something is unknown, say "unknown" and ask. Never fill a gap with a guess.
5. During a case, print the progress bar at the top of **every** reply. A stage with a STOP stays at 🔄 until Yair approves.

```text
Progress: [██░░░░░░] 2/8 · Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain (STOP 1) | ⬜ 4. Question & Metrics (STOP 2) | ⬜ 5. Analysis (STOP 3) | ⬜ 6. Reviewer Gate (STOP 4) | ⬜ 7. Visuals | ⬜ 8. Readout (STOP 5)
```

One `█` per completed stage.

## Rules for every number

1. **Definition first.** Formula, population, denominator and time window are written down before the query.
2. **Rerunnable.** Every number comes from a saved query or script.
3. **QA gate.** Run `standards/QA_GATE.md` before sharing. Check `BASE_CASES.md` for the matching trap.
4. **Fact or hypothesis.** An unproven cause is marked *hypothesis*. Impact is a low / base / high range, marked *estimate*.
5. **Answer first.** Then only the facts that change the decision.
6. **Corrections are stated.** If a number changes, say what changed and why.
7. **No leftovers.** Log and drop scratch tables.

## Technical notes

- Load CSVs with `load_csv` from `scripts/load_and_profile.py`, not `pd.read_csv`. It keeps IDs and leading zeros intact.
- Skills, commands and the `analysis-reviewer` agent load from `.claude/`. `vendor/` is a read-only snapshot. Personal skills go in `my-skills/`, then run `scripts/link_skills.sh`.
- Draw every chart with the `hub-charts` skill (`my-skills/hub-charts/`), so all charts share one style.
- Every final readout follows `templates/PRESENTATION_TEMPLATE.md`: 5 slides, approved findings only.
- Never commit raw data, query exports, credentials or keys.
