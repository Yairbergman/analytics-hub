"""Draw every chart in both themes from made-up data: python3 my-skills/hub-charts/scripts/gallery.py"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import numpy as np
import pandas as pd

import hub_charts as hc

OUT = Path(__file__).resolve().parents[1] / "gallery"
SRC = "Made-up demo data"


def charts():
    rng = np.random.default_rng(7)
    n = 60
    days = pd.date_range("2026-01-05", periods=n)
    users = np.linspace(8200, 6900, n) + rng.normal(0, 90, n)
    per_user = np.r_[np.full(30, 74), np.full(30, 86)] + rng.normal(0, 2.2, n)
    users[-1] *= 0.55
    credits = users * per_user
    usage = [("Credits", credits), ("Users", users), ("Per user", per_user)]
    context = dict(events=[("2026-02-04", "test starts"), ("2026-02-22", "rollout starts")],
                   shade=[("2026-02-22", "2026-03-05")], partial=True, source=SRC)
    sub = "Daily, all paid accounts, Jan 5 to Mar 5. Last day is partial"
    yield "three_axis", hc.three_axis(days, usage, "Fewer users, but each one uses about 16% more", sub, **context)
    yield "bands", hc.bands(days, usage, "Fewer users, but each one uses about 16% more", sub, **context)

    weeks = pd.date_range("2026-01-05", periods=14, freq="W-MON")
    yield "trend", hc.trend(weeks, {
        "Self-serve": np.linspace(.21, .34, 14) + rng.normal(0, .006, 14),
        "Sales-led": np.linspace(.26, .27, 14) + rng.normal(0, .006, 14),
        "Partner": np.linspace(.19, .18, 14) + rng.normal(0, .006, 14),
    }, "Self-serve activation passed the 30% target", "Activated within 7 days, share of weekly signups", SRC,
        focus="Self-serve", target=(.30, "Target 30%"), fmt=hc.pct)
    yield "hbars", hc.hbars(
        ["Setup errors", "Missing permission", "Timeout", "Bad input", "Other"], [.38, .22, .17, .13, .10],
        "Setup errors cause 38% of failed runs", "Share of failed runs, March, n = 2,400", SRC, focus="Setup errors",
        fmt=hc.pct, notes=["n = 912", "n = 528", "n = 408", "n = 312", "n = 240"])
    yield "funnel", hc.funnel(["Signup", "Setup", "First action", "Activated"], [12000, 8900, 4100, 3300],
                              "More than half are lost between setup and first action", "Signups in March", SRC)
    cohorts = pd.DataFrame([[1 if w == 0 else (.44 + .025 * c) * w ** -.32 if w + c < 8 else np.nan
                             for w in range(8)] for c in range(7)],
                           index=[f"{d:%b %-d}" for d in weeks[:7]], columns=[f"W{w}" for w in range(8)])
    yield "cohort_heatmap", hc.cohort_heatmap(
        cohorts, "Newer cohorts hold on better from week 1", "Share active per week since signup, cohort size in brackets",
        SRC, sizes=[1200, 1180, 1250, 1310, 1290, 1340, 1400])
    yield "waterfall", hc.waterfall(
        ("Q1", 4.2e6), [("New", 6.1e5), ("Expansion", 3.4e5), ("Churn", -5.2e5), ("Downgrade", -1.8e5)], "Q2",
        "Churn and downgrades ate most of the new revenue", "Recurring revenue, Q1 to Q2", SRC)
    yield "lift_ci", hc.lift_ci(
        ["All users", "1-10 seats", "11-50 seats", "51+ seats"], [.031, .052, .018, -.024], [.012, .024, -.011, -.069],
        [.050, .080, .047, .021], "The win comes from small teams", "Change in activation, test vs control, 95% interval",
        SRC)


if __name__ == "__main__":
    for theme in ("light", "dark"):
        hc.use(theme)
        for name, fig in charts():
            print(hc.save(fig, OUT / f"{name}_{theme}.png", dpi=110).name)
