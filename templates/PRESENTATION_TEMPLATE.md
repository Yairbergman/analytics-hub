# Executive Presentation Template — 5-Slide Visual Readout

Use this file for **every** final readout. Copy the five slides, fill them with approved findings only, and delete unused placeholders. Do not add slides, methodology essays, or extra sections. After the 5 slides, add the Speaker & Q&A Prep Card. It is not a 6th slide.

---

## Hard rules

1. **Answer first.** Lead with the decision-changing number. Findings only.
2. **Visual-first.** Every Findings and Recommendation slide includes a `hub-charts` chart or a compact diagram. Title = takeaway with the exact number. On the chart: metric, dimension, highlighted point, section labels and a "What we learn" line. Footer = population, time window, `n`.
3. **Match the chart to the insight.** Vary types across the deck. See the picker below.
4. **Text cap.** Zero prose paragraphs. Per slide: max 3–4 short bullets (≤ 10 words each) **or** a compact summary table (max 5 rows, 2–5 word cells). Caveats: max 3 one-liners (≤ 10 words each). Labels on the chart itself don't count toward the cap.
5. **Define jargon on first use.** Example: `Activation` = first value action.
6. **Neutral text + at most 2–3 chart colors.** 1 highlight accent, muted rest, thin gray line for SLA / target / baseline.
7. **Plain words.** "Roll out to X", never "ship". "Not proven" when the sample is too small.
8. **Segment cut before any blended average** when segments diverge. Check Simpson's paradox.

Also:

- Every number traces to a rerunnable script or query. If unknown, write `unknown`.
- Unproven causes are labeled *hypothesis*. Impact is **low / base / high**; estimates are marked *estimate*.
- After Reviewer Gate, only approved findings go on the slides.

### Chart picker (`hub-charts`)

| Insight | Chart |
|---|---|
| Journey CVR / biggest leak | `funnel` |
| Segment × dimension gap | segment heatmap |
| Retention by cohort | `cohort_heatmap` |
| Impact sizing / bridge to target | `waterfall` |
| Multi-metric comparison | `three_axis` or `bands` |
| Experiment / lift | `lift_ci` |
| Concentration / ranking | `hbars` |
| One group vs others or a target | `trend` |

Draw with `my-skills/hub-charts/`. For a segment heatmap, call `hc.use()` and plot with colours from `hc.C`.

---

## The 5-Slide Blueprint

Fill in this order. Do not reorder. Do not insert methodology, data-cleaning, or ERD slides.

| Slide | Job | Must contain |
|---|---|---|
| 1 | Answer first | 1-line headline + up to 4 KPIs + 1 Recommendation callout |
| 2 | Where users drop | `funnel` with step CVR + compact stage table (max 5 rows) |
| 3 | What we measure | Compact 4-column guardrail table |
| 4 | What the cuts show | Segment heatmap + 1 other matched chart + compact segment table |
| 5 | What to do | Impact × Effort 2×2 **or** `waterfall` + short action / rollout table + 3 caveats |

---

### Slide 1 — Executive Summary (Answer First)

**Headline (1 line):**
> `<Answer the business question with the headline number, denominator, and time window.>`

**Headline KPIs (max 4):**

| KPI | Current | vs. Target | Meaning |
|---|---|---|---|
| `<Activation>` | `<x.x%>` | `<+/- y.y pp>` | `<2–5 words>` |
| `<Adoption>` | `<x.x%>` | `<+/- y.y pp>` | `<2–5 words>` |
| `<Retention>` | `<x.x%>` | `<+/- y.y pp>` | `<2–5 words>` |
| `<North Star>` | `<value>` | `<+/- delta>` | `<2–5 words>` |

**Recommendation callout (1 line):**
> **Do this:** `<action>` · **Impact:** `<low / base / high>` · **Measure:** `<metric + window>`

Copy-ready Markdown:

```markdown
# Slide 1 — Executive Summary

> **<Headline answer in 1 line, with exact numbers.>**

| KPI | Current | vs. Target | Meaning |
|---|---|---|---|
| Activation | | | |
| Adoption | | | |
| Retention | | | |
| North Star | | | |

> **Recommendation:** <action> · Impact: low / base / high · Measure: <metric + window>
```

---

### Slide 2 — Journey Funnel & Step CVR

Primary visual: `hub-charts` `funnel`. Title = the biggest leak, with the exact step CVR.

Optional compact Mermaid (step CVR on every arrow) if the funnel image is not ready:

```mermaid
flowchart LR
    A["Signup<br/>n = <N0>"] -->|"CVR <p1>%"| B["Setup<br/>n = <N1>"]
    B -->|"CVR <p2>%"| C["First Action<br/>n = <N2>"]
    C -->|"CVR <p3>%"| D["Activation<br/>n = <N3>"]
```

**Stage table (max 5 rows):**

| Stage | Entered | Step CVR | Drop driver |
|---|---|---|---|
| Signup | | — | — |
| Setup | | | |
| First Action | | | |
| Activation | | | |

Rules:

- Step CVR = Converted ÷ Entered. Name the denominator.
- Drop driver is a finding with a number, or `unknown`. Label causes as *hypothesis* unless proven.
- Adapt stage names to the approved product flow. Keep the table at 5 rows; put extra stages on the funnel.

Copy-ready Markdown:

```markdown
# Slide 2 — Journey & Step CVR

> **Biggest leak:** <stage A → stage B> converts at <x.x%> (n = <entered>).

<funnel chart>

| Stage | Entered | Step CVR | Drop driver |
|---|---|---|---|
| | | | |
```

---

### Slide 3 — Metric Definitions & Hard Guardrails

One compact table. Each definition: formula, population, denominator, time window. Cells stay short; put the full formula in the Definition column only.

| Pillar | Definition | Current | Target / Floor |
|---|---|---|---|
| **Activation** | `<first-value action, window, ÷ start>` | | |
| **Adoption** | `<core action, frequency, ÷ eligible>` | | |
| **Retention** | `<returned in window, ÷ cohort>` | | |
| **North Star** | `<decision metric; formula + denominator>` | | |
| **Guardrails** | `<floors: error rate, SLA, revenue, …>` | | `<hard floor>` |

Rules:

- One definition per pillar.
- Current values come from QA-passed queries. Target / Floor comes from the approved question or `DATA_CONTEXT.md`.
- If a floor is unknown, write `unknown`.

Copy-ready Markdown:

```markdown
# Slide 3 — Definitions & Guardrails

| Pillar | Definition | Current | Target / Floor |
|---|---|---|---|
| Activation | | | |
| Adoption | | | |
| Retention | | | |
| North Star | | | |
| Guardrails | | | |
```

---

### Slide 4 — Findings & Segmentation

Every visual: **title = takeaway with exact numbers**. No body paragraph under a chart. Max 3–4 short bullets if a number needs a label.

#### 4a. Segmentation heatmap (mandatory)

Always run this cut before showing a blended average. If segments diverge, the heatmap is the finding.

- Rows = segment (e.g. company size).
- Columns = dimension (e.g. cloud or plan).
- Cell = the core rate, with `n` in the cell or a paired volume matrix.
- Color: muted sequential scale; accent only the worst (or best) cell.
- Title example: `Azure SMB connects at 18% vs. 41% blended (n = 1,240)`.

**Compact segment table (max 5 rows):**

| Segment | Volume | Core rate | Bottleneck |
|---|---|---|---|
| | | | |
| | | | |

Rules:

- Same population and denominator as Slides 1–3.
- If the blended rate hides a gap, put that in the chart title.
- Check Simpson's paradox: a rising blend with falling segment rates (or the reverse) is the finding.

#### 4b. Second chart — pick the one that matches the finding

Use a **different** type from 4a:

| Finding | Chart |
|---|---|
| Cohorts retain differently | `cohort_heatmap` |
| One driver dominates drop-off | `hbars` |
| Mix explains the blend | `bands` or a 100% stacked view via `hc.use()` |
| A test or lift | `lift_ci` |
| Rate moved over time | `trend` |

Chart checklist:

- [ ] Drawn with the `hub-charts` skill
- [ ] Title is the takeaway with exact numbers
- [ ] Metric (with formula) and dimension are written on the chart
- [ ] The one point is highlighted; each section has a short label
- [ ] A "What we learn" line closes the chart
- [ ] Footer names population, time window, and `n`
- [ ] 1 highlight accent, muted rest, thin gray line for SLA / target / baseline
- [ ] Direct labels
- [ ] Segment cut shown whenever a blended average appears
- [ ] Chart type matches the insight; Slide 4 does not repeat Slide 2's funnel

Copy-ready Markdown:

```markdown
# Slide 4 — Findings & Segmentation

> **Segment gap:** <segment × dimension> = <x.x%> vs. blended <y.y%> (n = <n>). Simpson check: <pass / fail>.

<segment heatmap>

| Segment | Volume | Core rate | Bottleneck |
|---|---|---|---|
| | | | |

<second chart: cohort_heatmap / hbars / trend / lift_ci>
```

---

### Slide 5 — Recommendation, Rollout & Caveats

Pair a compact visual with a short table. No "What could change this" paragraphs.

#### 5a. Visual — pick one

**Impact × Effort 2×2** (why #1 wins):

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

**Or** `waterfall`: current → each lever → target. Title example: `Closing the Azure gap adds +8 Week-4 accounts (base estimate)`.

#### 5b. Action table (max 3 rows)

Emphasize #1.

| Action | Scope | Impact | Effort |
|---|---|---|---|
| **#1 `<action>`** | `<who>` | `<low / base / high>` | `<S / M / L>` |
| #2 `<action>` | | | |
| #3 `<action>` | | | |

#### 5c. 30 / 60 / 90 (max 3 rows)

| Day | Do | Move on when |
|---|---|---|
| **30** | `<action>` | `<metric + threshold>` |
| **60** | | |
| **90** | | |

#### 5d. Caveats (max 3 one-liners, ≤ 10 words each)

- `<limitation + whether it flips the call>`
- `<limitation + whether it flips the call>`
- `<limitation + whether it flips the call>`

Copy-ready Markdown:

```markdown
# Slide 5 — Recommendation, Rollout & Caveats

> **#1:** <action> wins on impact × effort.

<2×2 or waterfall>

| Action | Scope | Impact | Effort |
|---|---|---|---|
| **#1** | | low / base / high | |

| Day | Do | Move on when |
|---|---|---|
| 30 | | |
| 60 | | |
| 90 | | |

- <caveat, ≤ 10 words>
- <caveat, ≤ 10 words>
- <caveat, ≤ 10 words>
```

---

## Assembly checklist (before Yair's final review)

- [ ] Exactly 5 slides, in this order
- [ ] Visual-first: Findings and Recommendation slides each have a chart or diagram
- [ ] Chart types vary; each chart matches its insight
- [ ] Text cap held: zero prose paragraphs; bullets ≤ 10 words or a compact table
- [ ] Slide 2 uses a `funnel` with step CVR
- [ ] Slide 3 defines Activation, Adoption, Retention, North Star, and Guardrails
- [ ] Slide 4 includes the mandatory segmentation heatmap; no blended average without it when segments diverge
- [ ] Slide 5 pairs a 2×2 or waterfall with a short action table, 30/60/90, and 3 one-line caveats
- [ ] Every number traces to a rerunnable script; QA gate passed; unproven causes labeled *hypothesis*
- [ ] Every `Q1..Qn` is explicitly answered in the readout (verified numbers, or not answerable from this data with a 1-line reason). No question left `[ ]`.
- [ ] Speaker & Q&A Prep Card is filled after the 5 slides: 30-second pitch + 5 tough follow-ups with verified numbers.

---

## Speaker & Q&A Prep Card

Fill this after the 5 slides. Yair uses it to open and to answer follow-ups. It is not a slide.

**30-second opening pitch** (headline answer + why it matters + recommendation):

> `<Headline number, denominator, time window.>` `<Why it matters for the decision.>` `<Recommendation: roll out to X / don't roll out yet.>`

**5 tough follow-ups.** Tailor them to the actual findings. Each answer is 2 sentences, backed by verified numbers.

| # | Follow-up | 2-sentence answer |
|---|---|---|
| 1 | Seasonality: is the move just the calendar? | |
| 2 | ARR vs. account weighting: does the story hold both ways? | |
| 3 | Excluded rows: what did we drop, and does it flip the call? | |
| 4 | How would we test the recommendation? | |
| 5 | Biggest risk if we roll this out? | |

Swap a row if a different follow-up is more likely for this case. Keep 5 rows. If a number is unknown, write `unknown`.
