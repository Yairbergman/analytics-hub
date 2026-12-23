---
name: hub-charts
description: Yair's house chart style. Use for every chart, graph, plot or visual made in this repo, in a notebook, a script or a readout, and whenever Yair says "graph", "chart", "plot", "three-axis" or "in my style". Takes priority over visualization-builder for how a chart looks.
---

# hub-charts

Draw with `scripts/hub_charts.py`. Don't style a chart by hand when a function here fits.

```python
import sys; sys.path.insert(0, "my-skills/hub-charts/scripts")   # from the repo root
import hub_charts as hc
hc.use("dark")   # "light" for slides and docs (default), "dark" for screens
```

## Pick the chart

Match the chart to the insight. Vary types across a readout.

| Insight | Function |
|---|---|
| Journey conversion / where people drop | `funnel` |
| Segment × dimension gap | heatmap: `hc.use()`, then matplotlib with colours from `hc.C` |
| Retention by cohort | `cohort_heatmap` |
| Impact sizing / bridge to target | `waterfall` |
| Multi-metric comparison | `three_axis` or `bands` |
| Experiment / lift | `lift_ci` |
| Concentration / ranking | `hbars` |
| One group vs others or a target | `trend` with `focus` |
| A total, its users, and the total per user | `three_axis` |

Examples of all eight functions are in `gallery/`. Rebuild with `python3 my-skills/hub-charts/scripts/gallery.py`.
If none fits, call `hc.use()` and use plain matplotlib with colours from `hc.C`.

Findings and Recommendation slides each need one of these charts (or a compact diagram such as Impact × Effort).

## Rules

1. The title is the takeaway, with its number. The subtitle has population, window and n.
2. Blue, orange, teal, purple, indigo, brown, in that order. A group keeps its colour on every chart.
3. Green and red only mean better and worse.
4. A dashed line with an open dot means the last period is not complete. Pass `partial=True`.
5. Mark releases with `events` and periods worth pointing at with `shade`.
6. Bars start at zero. On `three_axis` every axis starts at zero, and lines crossing means nothing, so never write a takeaway about a crossing.
7. Look at the saved picture before showing it: no overlapping labels, nothing cut off.
8. This repo is public. Gallery and example data stay made up.
