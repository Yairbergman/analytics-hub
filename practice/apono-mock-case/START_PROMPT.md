# START_PROMPT — Apono practice session in `analytics-hub`

## How to use
1. Open Claude Code in the `analytics-hub` repo root (so it loads `CLAUDE.md`).
2. Make sure the practice folder is in the repo at `practice/apono-mock-case/` (data in `practice/apono-mock-case/data/`).
3. Start the 45-minute timer, then paste the 1-line prompt below as your first message.

## Default prompt (Claude Code — `CLAUDE.md` auto-loaded)
```text
These are the files (`practice/apono-mock-case/INTERVIEW_TASK.md` and `practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv`), help with the analysis.
```
`CLAUDE.md` then runs the full Gate 1–3 protocol automatically, including the Progress Bar on every reply, the Table Map first, and Issues & Proposed Action Items for every data-quality flag.

## Quick Gate Prompts (full set in `CLAUDE_COMMANDS.md`)
```text
Gate 1 (schema/grain/ERD OK):  Approved, continue
Gate 2 (lock question):        Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
Gate 3 (before presenting):    Switch to adversarial Reviewer Gate: try to break every conclusion (alternative explanations, Simpson's paradox, join fan-out, duplicate rows, whale/concentration skew), say what evidence would flip each answer, and wait for my approval of each challenge before the readout.
Stuck / reset:                 Stop. List only what you've done so far and what you assume. Wait for my instruction.
```

## Fallback prompt (claude.ai web chats if `CLAUDE.md` isn't auto-loaded)
```text
This is an analytics interview practice session (Apono: cloud privileged access / JIT access). Follow CLAUDE.md and WORKFLOW.md in this repo exactly.

1. Read CLAUDE.md, WORKFLOW.md, CLAUDE_COMMANDS.md and practice/apono-mock-case/INTERVIEW_TASK.md. Also read practice/apono-mock-case/SOURCE.md for the column definitions only.
2. Profile everything in practice/apono-mock-case/data/ by running: python3 scripts/load_and_profile.py practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv
   (mechanical cleaning only; write cleaned output to data/cleaned/; never silently drop nulls and never decide a business-key dedup rule yourself - flag it for me).
3. Print the Progress Bar at the top of every reply. Show me, visually, Table Map first:
   - one Markdown Table Map for the source file (row count and column count in the header) with columns: Column, Plain-English Meaning, Type, Null %, Distinct, Unique or Multiple Rows? (`Unique (1:1)` or `Multiple rows (1:N)`). Define jargon in plain English on first use (e.g. Principal = the actor/who: human user, role, or service making the call),
   - an Issues & Proposed Action Items table for every data-quality flag (Issue, Evidence with exact count/%, Suggested Action Item with options if ambiguous, Needs Approval?),
   - a proposed entities-and-grain table (what one row represents, and any entities that could be derived from the columns, such as identity/principal, session, service/API action),
   - a Mermaid erDiagram clearly marked as PROPOSED,
   - key / uniqueness / duplicate / orphan checks on the proposed identifiers.
4. Then STOP at Gate 1. No analysis, no conclusions, no answers to the business questions, no charts. Wait for me to review, correct and approve the schema, grain and relationships before you continue. I approve every step.
```
