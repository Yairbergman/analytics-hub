# START_PROMPT — Apono practice session

## How to use
1. Open Claude Code in the `analytics-hub` repo root (so it loads `CLAUDE.md`).
2. Confirm `practice/apono-mock-case/` is present (data in `practice/apono-mock-case/data/`).
3. Start the 45-minute timer, then paste the 1-line prompt below.

## Default prompt (Claude Code — `CLAUDE.md` auto-loaded)
```text
These are the files (`practice/apono-mock-case/INTERVIEW_TASK.md` and `practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv`), help with the analysis.
```
`CLAUDE.md` then runs Gate 1–3: Progress Bar on every reply, then Quick Brief: Files & Questions, then Table Map, Clean now for true data bugs, and Notes for later for metric/domain choices.

## Quick Gate prompts (full set in `CLAUDE_COMMANDS.md`)
```text
Gate 1 (schema/grain/ERD OK):  Approved, continue
Gate 2 (lock question):        Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
Gate 3 (before presenting):    Switch to adversarial Reviewer Gate: try to break every conclusion (alternative explanations, Simpson's paradox, join fan-out, duplicate rows, whale/concentration skew), say what evidence would flip each answer, and wait for my approval of each challenge before the readout.
Stuck / reset:                 Stop. List only what you've done so far and what you assume. Wait for my instruction.
```

## Fallback prompt (claude.ai if `CLAUDE.md` is not auto-loaded)
```text
This is an analytics interview practice session (Apono: cloud privileged access / JIT access). Follow CLAUDE.md and WORKFLOW.md in this repo exactly.

1. Read CLAUDE.md, WORKFLOW.md, CLAUDE_COMMANDS.md, and practice/apono-mock-case/INTERVIEW_TASK.md. Read practice/apono-mock-case/SOURCE.md for column definitions only.
2. Profile the data: python3 scripts/load_and_profile.py practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv
   Mechanical prep only. Write cleaned output to data/cleaned/. Never silently drop nulls. Never decide a business-key dedup rule yourself — flag it for me.
3. Print the Progress Bar at the top of every reply. Then show me, in this order:
   - Quick Brief: Files & Questions — 1 plain-English line per file (filename, what it is, and rows × columns for data files or doc type for prompt/notes), then short bullets for every question or deliverable in INTERVIEW_TASK.md. If no question file was provided, say we'll define the business question at Step 4. Keep this short. Do not answer the questions yet,
   - one Markdown Table Map for the source file (row count and column count in the header) with: Column, Plain-English Meaning, Type, Null %, Distinct, Unique or Multiple Rows? (`Unique (1:1)` or `Multiple rows (1:N)`). Define jargon in plain English on first use (e.g. Principal = the actor/who: human user, role, or service making the call),
   - Clean now: true data bugs only (Issue, Evidence with exact count/%, Suggested fix). Ask before changing data,
   - Notes for later: 1-line bullets for metric/domain choices (blank optional columns, internal/service rows, which ID groups actors, how to define read vs write or failures). Do not ask for approval at Step 1,
   - a proposed entities-and-grain table (what one row represents; entities such as identity/principal, session, service/API action),
   - a Mermaid erDiagram clearly marked PROPOSED,
   - key / uniqueness / duplicate / orphan checks on the proposed identifiers.
4. STOP at Gate 1. No analysis, conclusions, answers, or charts. Wait for me to review, correct, and approve schema, grain, and relationships. I approve every step.
```
