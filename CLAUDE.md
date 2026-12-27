# analytics-hub: instructions for Claude

Yair Bergman's kit for analytics cases and assignments. When Yair brings a dataset or a task, even with only "These are the files, help with the analysis.", start `RUNBOOK.md` right away and follow it step by step.

## How to work here

1. Read `RUNBOOK.md`, then look in `data/raw/` (or the folder Yair names) for the data and the question.
2. The only steps you run without asking are the profile and mechanical cleaning: snake_case names and trimmed text. Dropping rows, exact duplicates included, needs Yair's approval.
3. Everything that shapes the analysis is a proposal: grain, keys, relationships, the business question, assumptions, derived columns and metric formulas, every finding. Show the evidence, say what is uncertain, then **stop and wait** at each STOP in the runbook.
4. If something is unknown, say "unknown" and ask. Never fill a gap with a guess.
5. During a case, print the progress bar at the top of **every** reply. A stage with a STOP stays at 🔄 until Yair approves. Directly below it, print the live **Questions** line for every `Q1..Qn`, then the pacing line.
6. **Answer every question.** Number them at Step 1 (`Q1`, `Q2`, …), or at STOP 2 if there was no question file. Never skip one silently. Mark `[x]` only after a verified answer. Never start the final readout while any question is still `[ ]`.
7. **Build Metrics & Segments** after Clean and STOP 2, before any analysis query. Propose only the derived columns this dataset needs, with 1-line formulas. Wait for Yair to approve, edit, or add columns. Every question then uses those same definitions.
8. **One question per turn.** Propose the cut for `[>] Qk`, run it, show the short story and a self-explaining chart, then ask: *"Lock Qk as `[x]` and move to Q(k+1), or slice it another way?"* Never dump every question at once.
9. **Pacing.** If one question runs long while others are still `[ ]`, give a 1-line nudge.

```text
Progress: [██░░░░░░] 2/8 · Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain (STOP 1) | ⬜ 4. Question & Metrics (STOP 2) | ⬜ 5. Analysis (STOP 3) | ⬜ 6. Reviewer Gate (STOP 4) | ⬜ 7. Visuals | ⬜ 8. Readout (STOP 5)
Questions: [ ] Q1 Access friction | [ ] Q2 Standing privilege | [ ] Q3 High-risk activity
Pacing (45m): Map & Clean: 8m · Metrics & Cuts: 7m · Q1..Qn: 18m · Reviewer + Charts: 7m · Readout & Q&A: 5m
```

One `█` per completed stage.

Status: `[x]` answered with verified numbers · `[>]` working on it now · `[ ]` not answered yet · `[!]` not answerable from the data (1-line reason).

## Rules for every number

1. **Definition first.** Formula, population, denominator and time window are written down before the query.
2. **Rerunnable.** Every number comes from a saved query or script.
3. **QA gate.** Run `standards/QA_GATE.md` before sharing. Check `BASE_CASES.md` for the matching trap. At Step 1, flag only Interview Trap Radar items the data actually triggers.
4. **Fact or hypothesis.** An unproven cause is marked *hypothesis*. Impact is a low / base / high range, marked *estimate*.
5. **Answer first.** Then only the facts that change the decision.
6. **Corrections are stated.** If a number changes, say what changed and why.
7. **No leftovers.** Log and drop scratch tables.

## Tell the story

From Yair's feedback on a practice case (2026-12-24). Applies to every finding, chart and readout.

1. **Tell it in this order:** what changed → how it did vs. the comparison → better or worse by X → try to break it by segment, time and guardrails → what to do.
2. **One headline number first.** Then only what supports or breaks it. No fluff, no long tables.
3. **Every graph explains itself.** Metric, dimension, the highlighted point, a label per section, and what we learn. Yair should never have to work out a graph. Details in the `hub-charts` skill.
4. **Plain words.** Say "roll out to X" or "don't roll out yet", never "ship". Say "not proven" when the data is too small.
5. **Second opinion before showing findings.** Run the `analysis-reviewer` agent on the draft, fix what it finds, then show Yair the short version. The reviewer checks analytical traps and ends with a 1-line *"What I caught & adjusted"* callout.

## Technical notes

- Load CSVs with `load_csv` from `scripts/load_and_profile.py`, not `pd.read_csv`. It keeps IDs and leading zeros intact.
- Skills, commands and the `analysis-reviewer` agent load from `.claude/`. `vendor/` is a read-only snapshot. Personal skills go in `my-skills/`, then run `scripts/link_skills.sh`.
- Draw every chart with the `hub-charts` skill (`my-skills/hub-charts/`), so all charts share one style. Match the chart to the insight; vary types across a deck.
- Every final readout follows `templates/PRESENTATION_TEMPLATE.md`: 5 slides, approved findings only. After the slides, write the Speaker & Q&A Prep Card.
- Never commit raw data, query exports, credentials or keys.

## Case outputs

- **Table map:** `Column | Meaning | Role | Distinct | Rows per value | Values`. Segment columns (≤ 15 distinct) list the value array, e.g. `['AWS', 'Azure', 'GCP']`. Dates, measures, and high-cardinality columns show min–max or 2–3 samples.
- **ERD:** `PK` and `FK` inside each Mermaid entity. Label every relationship with the join, e.g. `ON accounts.account_id = events.account_id (1:N)`.
- **Readout:** visual-first. Findings and Recommendation slides each include a chart or diagram. Zero prose paragraphs. Max 3–4 short bullets (≤ 10 words) or a compact table (max 5 rows). Caveats: max 3 one-liners. Slide 5 pairs a 2×2 or waterfall with a short action table.
- **Q&A prep:** after the 5 slides, a 30-second opening pitch and 5 tough follow-ups, each with a 2-sentence answer from verified numbers.
