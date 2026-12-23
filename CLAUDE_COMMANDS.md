# Claude commands — interview copy-paste prompts

Ready-to-paste prompts for a 45-minute analytics interview.

---

## 1. Opening

**When:** Minute 0, before any analysis.

**Default (Claude Code — `CLAUDE.md` auto-loaded):**
```text
These are the files, help with the analysis.
```
`CLAUDE.md` runs the full Gate 1–3 protocol: Progress Bar on every reply, then **Quick Brief: Files & Questions**, then Table Map, Clean now for true data bugs, and Notes for later for metric/domain choices. If the files are not in `data/raw/` or `practice/`, name them in the same one-liner.

**Fallback (web chats where `CLAUDE.md` is not auto-loaded):**
```text
This is an analytics interview task. Read the question file and the data, run a basic profile, and show me: Progress Bar; then Quick Brief: Files & Questions (1 plain-English line per file: filename, what it is, and rows × columns for data files or doc type for prompt/notes; then short bullets for every question or deliverable — if no question file yet, say we'll define the business question at Step 4); then Table Map (one Markdown table per source file: Column, Plain-English Meaning, Type, Null %, Distinct, Unique or Multiple Rows?); Clean now (true data bugs only: Issue, Evidence, Suggested fix — ask before changing data); Notes for later (1-line bullets for metric/domain choices — do not ask for approval at Step 1); then proposed relationships. No analysis yet, no conclusions. Define jargon in plain English (e.g. Principal = the actor/who: human user, role, or service making the call). I approve every step before you continue.
```

---

## 2. Approve or correct

**Schema, grain, ERD, or business question looks right:**
```text
Approved, continue
```

**A proposed relationship or cardinality is wrong:**
```text
Fix the relationship between X and Y, it's many-to-many
```

**Grain or join key needs a correction:**
```text
Wait — the grain of table X is one row per [entity] per [time unit], not [what you wrote]. Update the ERD and show me again before continuing.
```

**Lock the business question before any analysis:**
```text
Write down the exact business question and our upfront assumptions in ASSUMPTIONS.md first. Show them to me for approval before running any analysis.
```

---

## 3. Transition

**Approved ERD and business question → SQL:**
```text
Approved. Move to SQL: write the QA checks first (row counts, unique IDs, nulls, unmapped keys), then the main query answering our approved business question. Show me the SQL and row counts before interpreting.
```

**Verified numbers → first chart:**
```text
The numbers are verified. Build the first chart in notebooks/04_visualizations.ipynb: one clear takeaway in the title, labeled axes, exact sample size/denominator in the subtitle, and no extra clutter.
```

**Final readout (after Reviewer Gate):**
```text
Draft the 5-slide executive readout from templates/PRESENTATION_TEMPLATE.md using approved findings only. Answer first. Include the journey flowchart with step-to-step CVR, Activation/Adoption/Retention/Guardrails, a mandatory segmentation cut, and caveats. Label any unproven cause as a hypothesis.
```

---

## 4. Stuck

**Claude moves too fast, invents a claim, or goes off-track:**
```text
Stop. List only what you've done so far and what you assume. Wait for my instruction.
```
