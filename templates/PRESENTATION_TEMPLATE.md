# Executive Presentation Template — 5-Slide Zero-Fluff Readout

Use this file for **every** final readout. Copy the five slides, fill them with approved findings only, and delete unused placeholders. Do not add slides, methodology essays, or extra sections.

---

## Strict Zero-Fluff Rules

These rules are mandatory on every slide, card, chart, and table.

1. **Answer first; findings only.** Lead with the decision-changing answer. No filler paragraphs, no methodology essays, no meta-commentary ("this analysis shows…", "we looked at…", "as discussed above").
2. **1 chart = 1 crisp headline takeaway with exact numbers.** The chart title *is* the takeaway. Put the denominator, population, and time window in the subtitle. No chart without a number.
3. **Max 1–2 short lines per card/slide.** Define any domain/cloud jargon in plain English on first use (example: `Activation` = "the user completed the first value action").
4. **Neutral text + at most 2–3 chart colors.** Use **1 highlight accent** for the finding, **muted neutral** for the rest, and a **thin gray line** for SLA / target / baseline (dashed means an unfinished period). No rainbow palettes, no decorative color.
5. **Never show blended averages without a segment cut when segments diverge.** Always check Simpson's paradox before a blended number appears on a slide. If segments disagree, the segment cut is the finding; the blend is supporting context only.

Additional hard constraints:

- Every number traces to a rerunnable script or query. If unknown, write `unknown`.
- Unproven causes are labeled *hypothesis*. Impact is **low / base / high**; estimates are marked *estimate*.
- After Reviewer Gate, only approved findings go on the slides.

---

## The 5-Slide Executive Readout Blueprint

Fill in this order. Do not reorder. Do not insert methodology, data-cleaning, or ERD slides.

| Slide | Job | Must contain |
|---|---|---|
| 1 | Answer first | 1–2 line headline + up to 4 KPIs + 1 Recommendation callout |
| 2 | Where users drop | Horizontal journey flowchart with step CVR on every arrow + stage table |
| 3 | What we measure | 4-column guardrail table: Activation, Adoption, Retention, Efficiency / North Star, Risks & Hard Guardrails |
| 4 | What the cuts show | Mandatory segmentation heatmap + segment table; cohort retention; concentration ranking; mix breakdown |
| 5 | What to do | Impact × Effort 2×2; upside vs. risks; action table; 30/60/90 plan; reviewer caveats |

---

### Slide 1 — Executive Summary (Answer First)

**Headline (1–2 lines):**
> `<Answer the business question with the headline number, denominator, and time window.>`

**Headline KPIs (max 4):**

| KPI | Current | vs. Target / Baseline | One-line meaning |
|---|---|---|---|
| `<Activation CVR>` | `<x.x%>` | `<+/- y.y pp>` | `<plain English>` |
| `<Adoption>` | `<x.x%>` | `<+/- y.y pp>` | `<plain English>` |
| `<Retention>` | `<x.x%>` | `<+/- y.y pp>` | `<plain English>` |
| `<North Star / Efficiency>` | `<value>` | `<+/- delta>` | `<plain English>` |

**Recommendation callout (1 concrete action):**
> **Do this:** `<specific action>` · **Expected impact:** `<low / base / high>` · **Measure:** `<metric + window>`

Copy-ready Markdown:

```markdown
# Slide 1 — Executive Summary

> **<Headline answer in 1–2 lines, with exact numbers.>**

| KPI | Current | vs. Target / Baseline | Meaning |
|---|---|---|---|
| Activation | | | |
| Adoption | | | |
| Retention | | | |
| North Star | | | |

> **Recommendation:** <one concrete action> · Impact: low / base / high · Measure: <metric + window>
```

---

### Slide 2 — Product Journey Flowchart & Step-to-Step CVR

Show the end-to-end user/product flow left to right. Put **step CVR % on every arrow**. Pair the flowchart with the compact stage table. Adapt stage names to the approved product flow; keep the drop-off branch.

**Copy-ready Mermaid (horizontal):**

```mermaid
flowchart LR
    A["Signup<br/>n = <N0>"] -->|"CVR <p1>%"| B["Terms / SSO<br/>n = <N1>"]
    B -->|"CVR <p2>%"| C["Setup<br/>n = <N2>"]
    C -->|"CVR <p3>%"| D["First Action<br/>n = <N3>"]
    D -->|"CVR <p4>%"| E["Activation<br/>n = <N4>"]
    E -->|"CVR <p5>%"| F["Retention<br/>n = <N5>"]
    A -.->|"Drop-off <d1>%"| X["Drop-off"]
    B -.->|"Drop-off <d2>%"| X
    C -.->|"Drop-off <d3>%"| X
    D -.->|"Drop-off <d4>%"| X
    E -.->|"Drop-off <d5>%"| X
```

**Stage table:**

| Stage | Entered | Converted | Step CVR | Cumulative CVR | Primary Drop-off Driver |
|---|---|---|---|---|---|
| Signup | | — | — | 100% | |
| Terms / SSO | | | | | |
| Setup | | | | | |
| First Action | | | | | |
| Activation | | | | | |
| Retention | | | | | |

Rules for this slide:

- Step CVR = Converted ÷ Entered at that stage. Name the denominator.
- Cumulative CVR = Converted at that stage ÷ Signup (or the approved journey start).
- Primary Drop-off Driver is a finding with a number, or `unknown`. Label causes as *hypothesis* unless proven.
- Chart/flow title = the single biggest leak, with the exact CVR.

Copy-ready Markdown:

```markdown
# Slide 2 — Journey & Step CVR

> **Biggest leak:** <stage A → stage B> converts at <x.x%> (n = <entered>).

<paste Mermaid flowchart with CVR on every arrow>

| Stage | Entered | Converted | Step CVR | Cumulative CVR | Primary Drop-off Driver |
|---|---|---|---|---|---|
| | | | | | |
```

---

### Slide 3 — Metric Definitions & Hard Guardrails

Define the operating metrics before any finding chart. Use this exact 4-column table. Keep each definition operational: formula, population, denominator, time window.

| Pillar | Exact Operational Definition | Current | Target / Floor |
|---|---|---|---|
| **Activation** | `<who did which first-value action, within what window, ÷ which start population>` | | |
| **Adoption** | `<who used the core action at the approved frequency, ÷ which activated or eligible population>` | | |
| **Retention** | `<who returned / remained active in the approved window, ÷ which cohort>` | | |
| **Efficiency / North Star** | `<the one metric the decision optimizes; formula + denominator>` | | |
| **Risks & Hard Guardrails** | `<floors that must not be crossed: error rate, SLA, support load, revenue, compliance, etc.>` | | `<hard floor>` |

Rules for this slide:

- One definition per pillar. No synonyms, no blended "engagement" unless that is the approved metric.
- Current values come from the QA-passed queries. Target / Floor comes from the approved business question or `DATA_CONTEXT.md`.
- If a floor is unknown, write `unknown` and do not invent a target.

Copy-ready Markdown:

```markdown
# Slide 3 — Definitions & Guardrails

| Pillar | Exact Operational Definition | Current | Target / Floor |
|---|---|---|---|
| Activation | | | |
| Adoption | | | |
| Retention | | | |
| Efficiency / North Star | | | |
| Risks & Hard Guardrails | | | |
```

---

### Slide 4 — Findings & Segmentation (1 Chart = 1 Takeaway)

Every visual on this slide follows: **title = takeaway with exact numbers**. Max 1–2 short lines of body text under a chart. Mandatory order:

#### 4a. Segmentation Cut (mandatory)

Always run this cut before showing a blended average. If segments diverge, the heatmap is the finding.

**Heatmap / matrix spec** (example: Company Size × Product/Integration):

- Rows = segment (e.g. company size).
- Columns = dimension (e.g. product or integration).
- Cell value = the core rate (Activation CVR or the approved core metric), with `n` in the cell or a paired volume matrix.
- Color: muted sequential scale; highlight only the worst (or best) cell with the accent color.
- Title example: `SMB × Integration B activates at 18% vs. 41% blended (n = 1,240)`.

**Compact segment table:**

| Segment | Volume | Activation CVR | Core Metric | Retention | Primary Bottleneck |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| Blended (reference only) | | | | | |

Rules:

- Same population and denominator as Slides 1–3.
- If the blended rate hides a gap, say so in the chart title. Do not lead with the blend.
- Check Simpson's paradox: a rising blend with falling segment rates (or the reverse) is the finding.

#### 4b. Cohort Retention Proof

**Retention curve spec:**

- X = days / weeks since activation (or since signup, if that is the approved definition).
- Y = retention %.
- Series: **fast-activated / treatment cohort** (accent) vs. **baseline / manual cohort** (muted).
- Thin gray line = target / baseline retention if a floor exists.
- Direct labels at the decision point (e.g. D7, D30), with `n` per cohort.
- Title example: `Fast-activated users retain 46% at D30 vs. 29% manual (n = 820 / 1,140)`.

#### 4c. Concentration / Friction Ranking

**Horizontal bar chart spec:**

- Sort largest-first.
- Direct value labels on every bar (count or % + `n`).
- Accent the #1 bar; mute the rest.
- Title example: `Setup errors drive 38% of drop-off (n = 2,410 drop-offs)`.
- Show top-account or top-driver concentration so whales cannot hide behind an average.

#### 4d. Mix / Composition Breakdown

**100% stacked bar spec** (use where mix can explain the blend):

- 2–3 categories max.
- Compare the same segments or time windows used above.
- Direct % labels on each stack.
- Title example: `Enterprise is 22% of signups but 51% of retained accounts`.

Copy-ready Markdown:

```markdown
# Slide 4 — Findings & Segmentation

> **Segment gap:** <segment × dimension> = <x.x%> vs. blended <y.y%> (n = <n>). Simpson check: <pass / fail + one line>.

| Segment | Volume | Activation CVR | Core Metric | Retention | Primary Bottleneck |
|---|---|---|---|---|---|
| | | | | | |

**Cohort retention:** <fast-activated / treatment> <x.x%> vs. <baseline / manual> <y.y%> at <window>.
**Concentration:** <top driver> = <x.x%> of <drop-off / volume> (n = <n>).
**Mix:** <category> is <x%> of <population> and <y%> of <outcome>.
```

Chart checklist for Slide 4 (and any chart in `notebooks/04_visualizations.ipynb`):

- [ ] Drawn with the `hub-charts` skill
- [ ] Title is the takeaway with exact numbers
- [ ] Subtitle names population, denominator, time window, and `n`
- [ ] 1 highlight accent, muted rest, thin gray line for SLA / target / baseline
- [ ] Direct labels; no legend hunt
- [ ] Segment cut shown whenever a blended average appears

---

### Slide 5 — Prioritized Recommendation, Rollout Plan & Caveats

#### 5a. Impact × Effort 2×2 Matrix

Prove why Recommendation #1 wins. Place every candidate in one quadrant.

```text
High Impact |  Recommendation #1    |  Do next
            |  (high impact,        |  (high impact,
            |   low effort)         |   high effort)
            |-----------------------|----------------------
Low Impact  |  Fill-ins only        |  Avoid / later
            |  (low impact,         |  (low impact,
            |   low effort)         |   high effort)
            +-----------------------+----------------------
                 Low Effort                  High Effort
```

Copy-ready Mermaid:

```mermaid
quadrantChart
    title Impact × Effort — Recommendation #1 wins
    x-axis Low Effort --> High Effort
    y-axis Low Impact --> High Impact
    quadrant-1 High impact, high effort
    quadrant-2 High impact, low effort
    quadrant-3 Low impact, low effort
    quadrant-4 Low impact, high effort
    Rec 1: [0.25, 0.85]
    Rec 2: [0.70, 0.75]
    Rec 3: [0.30, 0.35]
```

If Mermaid quadrant charts are unavailable, use the ASCII 2×2 above and name each recommendation in its quadrant.

#### 5b. Upside vs. Risks & Hard Guardrails

Side-by-side. 2–3 tight bullets each.

| Upside | Risks & Hard Guardrails |
|---|---|
| `<upside 1 + number>` | `<risk 1 + floor that must hold>` |
| `<upside 2 + number>` | `<risk 2 + floor that must hold>` |
| `<upside 3 + number>` | `<risk 3 + floor that must hold>` |

#### 5c. Action Table

Emphasize #1 (bold the row or prefix with `**#1**`).

| Action | Scope | Expected Impact | Effort | Owner |
|---|---|---|---|---|
| **#1 `<action>`** | `<who / where>` | `<low / base / high>` | `<S / M / L>` | `<owner>` |
| #2 `<action>` | | | | |
| #3 `<action>` | | | | |

#### 5d. 30 / 60 / 90-Day Experiment & Rollout Plan

| Window | Hypothesis | Ship criteria | Hard guardrail floor |
|---|---|---|---|
| **30 days** | `<if we do X, metric Y moves by Z>` | `<metric + threshold + n>` | `<floor that stops the ship>` |
| **60 days** | | | |
| **90 days** | | | |

#### 5e. Reviewer Gate Caveats

2–3 honest limitations and how each affects the conclusion. No methodology essay.

| Limitation | How it affects the conclusion |
|---|---|
| `<e.g. short window / missing field / self-selection>` | `<weakens / does not flip / would flip if …>` |
| | |
| | |

Copy-ready Markdown:

```markdown
# Slide 5 — Recommendation, Rollout & Caveats

> **#1:** <action> wins on impact × effort: <one-line proof>.

| Upside | Risks & Hard Guardrails |
|---|---|
| | |

| Action | Scope | Expected Impact | Effort | Owner |
|---|---|---|---|---|
| **#1** | | low / base / high | | |

| Window | Hypothesis | Ship criteria | Hard guardrail floor |
|---|---|---|---|
| 30 days | | | |
| 60 days | | | |
| 90 days | | | |

| Limitation | How it affects the conclusion |
|---|---|
| | |
```

---

## Assembly checklist (before Yair's final review)

- [ ] Exactly 5 slides, in this order
- [ ] Zero-fluff rules held: answer first, findings only, 1 chart = 1 numbered takeaway
- [ ] Slide 2 flowchart has step CVR on every arrow + the stage table
- [ ] Slide 3 defines Activation, Adoption, Retention, Efficiency / North Star, and Risks & Hard Guardrails
- [ ] Slide 4 includes the mandatory segmentation cut; no blended average without it when segments diverge
- [ ] Slide 5 has the 2×2, action table with #1 emphasized, 30/60/90 plan, and 2–3 reviewer caveats
- [ ] Every number traces to a rerunnable script; QA gate passed; unproven causes labeled *hypothesis*
