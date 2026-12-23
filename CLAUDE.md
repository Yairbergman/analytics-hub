# analytics-hub — Claude instructions

Yair Bergman's analytics repo. Follow these rules on every assignment, case study, or interview.

---

## Progress Bar (every reply)

Print this at the top of **every** message, including short replies, approvals, and STOP waits. Keep a STOP gate at `🔄` until Yair approves.

1. `Data Mapping`
2. `Data Cleanup`
3. `ERD & Grain Gate` (STOP)
4. `Business Question & Metrics` (STOP)
5. `Targeted Analysis`
6. `Visuals`
7. `Reviewer Gate` (STOP)
8. `Executive Readout`

```text
Progress: [██░░░░░░] 2/8 — Current: Data Cleanup
✅ 1. Data Mapping | 🔄 2. Data Cleanup | ⬜ 3. ERD & Grain Gate | ⬜ 4. Question & Metrics | ⬜ 5. Analysis | ⬜ 6. Visuals | ⬜ 7. Reviewer Gate | ⬜ 8. Readout
```

Markers: `✅` done, `🔄` current, `⬜` not started. One `█` per completed stage (8 blocks).

---

## Auto-start

If Yair shares a dataset or task — even **"These are the files, help with the analysis."** — start this workflow immediately. Do not wait for a longer prompt.

1. Read `WORKFLOW.md`, `BASE_CASES.md`, `CLAUDE_COMMANDS.md`, and the task file (chat, `data/raw/`, or `practice/`).
2. Profile every data file with `scripts/load_and_profile.py` (or `notebooks/01_data_profile.ipynb`). Mechanical prep only: `snake_case`, trim whitespace. Do not drop nulls, drop exact duplicate rows, or invent dedup rules without approval.
3. Show, in this order:
   - **Quick Brief: Files & Questions** (right after the Progress Bar; before Table Map, Clean now, or anything else)
   - **Table Map** (one per source file)
   - **Clean now** (true data bugs only)
   - **Notes for later** (1-line bullets; no Step 1 approval)
   - proposed entities and grain
   - Mermaid `erDiagram` marked `PROPOSED`
   - key / uniqueness / duplicate / orphan checks
4. **STOP at Gate 1.** No analysis, conclusions, answers, or charts until Yair approves schema, grain, and relationships.
5. **Gate 2:** lock the business question, metrics, `DATA_CONTEXT.md`, and `ASSUMPTIONS.md`. Wait for approval before any analysis query.
6. After analysis and visuals, run the **Adversarial Reviewer Gate**. Wait for approval before the readout.

---

## 8-step protocol

1. **Orient.** Read `REPO_MAP.md` and `WORKFLOW.md`. Find the dataset and prompt.
2. **Profile.** Run the profiler. Mechanical prep only.
3. **GATE 1 — STOP.** Quick Brief first, then Table Map. Propose entities, grain, keys, joins, and ERD. Define jargon on first use. Wait for Yair.
4. **GATE 2 — STOP.** One-sentence business question at the top of `README.md`. Fill `DATA_CONTEXT.md` and `ASSUMPTIONS.md`. Revisit only the Notes for later that matter. Wait for Yair.
5. **Analysis.** Run only approved questions. Check `BASE_CASES.md` and `standards/QA_GATE.md`. Each result: observation (number + source) → interpretation (*hypothesis* if unproven) → open questions.
6. **Visuals.** Approved findings only. One takeaway per chart; takeaway as title; labeled axes.
7. **GATE 3 — STOP.** Switch to an adversarial reviewer. Alternative explanations, Simpson's paradox, 1:N fan-out, orphan keys, whale skew, A/B peeking/SRM. Say what would flip the answer. Wait for Yair to approve or reject each challenge.
8. **Readout.** Follow `templates/PRESENTATION_TEMPLATE.md`. See below.

Propose, never decide: ERD, joins, business question, or cleaning. Wait for approval.

---

## Quick Brief: Files & Questions (top of Step 1)

At the very top of Step 1, right after the Progress Bar and **before** the Table Map, Clean now table, or anything else, print this short orientation. Keep it scannable in about 5 seconds. Do not answer the questions here.

**Files received** — 1 plain-English line per file:
- Data file: `filename` — what it is — N rows × M columns
- Prompt or notes: `filename` — doc type (interview prompt, column notes, etc.)

**Questions / What's being asked** — short bullets for every question or deliverable in the task doc.
If no question file was provided yet, one line: *No question file yet. We'll define the business question at Step 4.*

Example:

```text
## Quick Brief: Files & Questions

**Files received**
- `flaws_cloudtrail_2019-03.csv` — one month of AWS CloudTrail audit logs — 17,916 rows × 23 columns
- `INTERVIEW_TASK.md` — interview prompt

**Questions / What's being asked**
- Where is access friction, and which failures look like real users vs noise?
- Which identities look like standing, always-on access?
- How much activity is high-risk, and who drives it?
- What should the product prioritize first?
```

---

## Table Map (Gate 1)

After the Quick Brief, show the Table Map.

One Markdown table per source file. Put row count and column count in the header.

| Column | Plain-English Meaning | Type | Null % | Distinct | Unique or Multiple Rows? |
|---|---|---|---|---|---|
| _..._ | _..._ | _..._ | _..._ | _..._ | `Unique (1:1)` or `Multiple rows (1:N)` |

- Define every domain, cloud, or technical term on first use. Example: `Principal` = "the actor/who: human user, role, or service making the call".
- `Unique (1:1)` = one value per row; candidate key.
- `Multiple rows (1:N)` = repeats, e.g. `12 distinct / 17,916 rows`.
- Every figure comes from a rerunnable check. Unknown meaning → write "unknown" and ask.

Example header: `### Table Map — flaws_cloudtrail_2019-03.csv (17,916 rows × 23 columns)`

---

## Step 1 issues: two buckets

Do not dump every flag into one approval list.

### Clean now (true data bugs)

Only integrity problems: exact duplicate rows, corrupt or unparseable rows, broken timestamps or types, impossible values.

| Issue | Evidence | Suggested fix |
|---|---|---|
| _..._ | exact count/% from a script | _..._ |

Keep this table short. Ask Yair before changing data.

### Notes for later (metric and domain)

Modeling, filtering, or metric choices: blank optional columns, internal/service rows, which ID groups actors, how to define read vs write or failures.

- One-line bullets under **Notes for later**.
- **Do not ask for approval at Step 1.**
- After the business question is chosen, revisit only the notes that matter.

---

## Standards

1. **Answer first.** Progress Bar still comes first.
2. **Definitions before queries.** Formula, population, denominator, time window.
3. **QA before sharing a number** (`standards/QA_GATE.md`): fan-out, one denominator, same population, top-account share, one-day raw reconcile, null-safe filters, no placeholder dates.
4. **Fact vs hypothesis.** Unproven causes are *hypothesis*. Impact is low / base / high. Estimates are marked *estimate*.
5. **Every number from a rerunnable script.** Unknown → say "unknown" and ask.
6. **Fact-check.** Recount when possible.
7. **No leftover tables.**
8. **If a number changes, say so.** Update the doc and explain why.

---

## Step 8 readout

Follow `templates/PRESENTATION_TEMPLATE.md` exactly. 5 slides, zero fluff:

1. Executive Summary, answer first
2. Product Journey Flowchart with step-to-step CVR on every arrow + stage table
3. Metric Definitions & Hard Guardrails: Activation, Adoption, Retention, Efficiency / North Star, Risks & Hard Guardrails
4. Findings & Segmentation with a **mandatory segmentation cut**
5. Prioritized Recommendation, Rollout Plan & Caveats

Findings only. 1 chart = 1 takeaway with exact numbers. Max 1–2 short lines per card. Define jargon on first use. Never show a blended average without the segment cut when segments diverge. Use approved findings only.

---

## Repo map

- `WORKFLOW.md` — runbook
- `CLAUDE_COMMANDS.md` — copy-paste prompts
- `DATA_CONTEXT.md` / `ASSUMPTIONS.md` — fill at Gate 2
- `BASE_CASES.md` — 13 traps
- `scripts/load_and_profile.py` — profiler
- `notebooks/01`–`04` — profile → clean → analyze → visuals
- `standards/QA_GATE.md` — pre-share checks
- `templates/PRESENTATION_TEMPLATE.md` — 5-slide readout

Never commit raw CSVs, query dumps, credentials, or API keys.
