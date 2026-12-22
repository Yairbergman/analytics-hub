# Claude Commands — Interview Copy-Paste Prompts

Ready-to-paste prompts for running a disciplined, human-in-the-loop 45-minute analytics interview on the interviewer's machine.

---

## 1. Opening Command
**When to use:** Minute 0, right after opening the repo and dataset — before any analysis starts.

**Default (Claude Code / this repo — `CLAUDE.md` auto-loaded):**
```text
These are the files, help with the analysis.
```
`CLAUDE.md` handles the full Gate 1–3 protocol automatically, including the Progress Bar on every reply, the Table Map first, and Issues & Proposed Action Items for every data-quality flag. If the files are not already in `data/raw/` or a `practice/` subfolder, name them in the same one-liner.

**Fallback (web chats where `CLAUDE.md` is not auto-loaded):**
```text
This is an analytics interview task. Read the question file and the data structure, run a basic profile, and show me the Progress Bar, then a Table Map first (one Markdown table per source file: Column, Plain-English Meaning, Type, Null %, Distinct, Unique or Multiple Rows?), then Issues & Proposed Action Items, then proposed relationships between tables — no analysis yet, no conclusions. Define jargon in plain English (e.g. Principal = the actor/who: human user, role, or service making the call). I approve every step before you continue.
```

---

## 2. Short Approval & Correction Commands

**When to use:** The proposed schema, grain, ERD, or business question looks right and you want to move to the next gate.
```text
Approved, continue
```

**When to use:** A proposed table relationship or cardinality is wrong (e.g., 1:N proposed when it is actually M:N).
```text
Fix the relationship between X and Y, it's many-to-many
```

**When to use:** A proposed grain or join key needs a quick correction before writing any queries.
```text
Wait — the grain of table X is one row per [entity] per [time unit], not [what you wrote]. Update the ERD and show me again before continuing.
```

**When to use:** Locking in the business question and assumptions before any exploratory analysis runs.
```text
Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
```

---

## 3. Transition Commands

**When to use:** Moving from profiling and approved ERD/business question into SQL queries.
```text
Approved. Move to SQL: write the QA checks first (row counts, unique IDs, nulls, unmapped keys), then the main query answering our approved business question. Show me the SQL and row counts before interpreting.
```

**When to use:** Moving from verified numbers to your first visual chart.
```text
The numbers are verified. Build the first chart in notebooks/04_visualizations.ipynb: one clear takeaway in the title, labeled axes, exact sample size/denominator in the subtitle, and no extra clutter.
```

**When to use:** Final 10 minutes — assembling the executive readout from verified findings only.
```text
Draft the executive summary from our verified findings only: problem definition, brief methodology, 3–5 findings with exact numbers (each linked to its query/script), key limitations, and one concrete recommendation. Label any unproven cause as a hypothesis.
```

---

## 4. Course-Correct ("Stuck") Command
**When to use:** Claude moves too fast, invents a claim, or goes off-track — hit the brakes immediately.
```text
Stop. List only what you've done so far and what you assume. Wait for my instruction.
```
