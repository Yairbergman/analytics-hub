"""House chart style: one call per chart, light or dark, ready for a slide.

    import hub_charts as hc
    hc.use("dark")                      # or "light" (default)
    fig = hc.three_axis(df["day"], [("Credits", df.credits), ("Users", df.users), ("Per user", df.per_user)],
                        title="...", subtitle="...", events=[("2026-03-10", "rollout")], partial=True)
    hc.save(fig, "outputs/usage.png")

Every function takes title (the takeaway), subtitle (population, window, n) and source, and returns a figure.
Dashed line or open dot = the period is not complete yet. Green and red = better and worse, never a category.
"""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.ticker import FuncFormatter

THEMES = {
    "light": dict(surface="#ffffff", ink="#141413", ink2="#424245", ink3="#6e6e73", rule="#e5e5ea", rest="#c7c7cc",
                  shade="#f2f2f7", blue="#0088ff", orange="#ff8d28", purple="#cb30e0", teal="#00a5b3",
                  indigo="#6155f5", brown="#ac7f5e", good="#34c759", bad="#ff383c",
                  text=dict(blue="#1e6ef4", orange="#c55300", purple="#b02fc2", teal="#008198",
                            indigo="#564ade", brown="#956d51", good="#008932", bad="#e9152d")),
    "dark": dict(surface="#1c1c1e", ink="#f5f5f7", ink2="#d1d1d6", ink3="#a1a1a6", rule="#38383a", rest="#636366",
                 shade="#2c2c2e", blue="#0091ff", orange="#ff9230", purple="#db34f2", teal="#00d2e0",
                 indigo="#6d7cff", brown="#b78a66", good="#30d158", bad="#ff4245", text={}),
}
ORDER = ["blue", "orange", "teal", "purple", "indigo", "brown"]
C = {}


def use(theme="light"):
    """Set the theme for every chart drawn after this call, including plain matplotlib ones."""
    C.clear()
    C.update(THEMES[theme])
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 11,
        "figure.facecolor": C["surface"], "axes.facecolor": C["surface"], "savefig.facecolor": C["surface"],
        "text.color": C["ink"], "axes.labelcolor": C["ink3"], "axes.titlecolor": C["ink"],
        "axes.titlesize": 14, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "xtick.color": C["ink3"], "ytick.color": C["ink3"], "xtick.major.size": 0, "ytick.major.size": 0,
        "axes.edgecolor": C["rule"], "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.grid": True, "axes.grid.axis": "y", "grid.color": C["rule"], "grid.linewidth": 0.8,
        "axes.axisbelow": True, "legend.frameon": False, "lines.linewidth": 2,
        "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
        "axes.prop_cycle": plt.cycler(color=[C[k] for k in ORDER]),
    })


def text_color(name):
    """The readable shade of a series colour, for words and tick labels."""
    return C["text"].get(name, C[name])


def short(v, _=None):
    """1234567 -> 1.2M, 480000 -> 480k."""
    for size, unit in ((1e9, "B"), (1e6, "M"), (1e3, "k")):
        if abs(v) >= size:
            return f"{v / size:.1f}".rstrip("0").rstrip(".") + unit
    return f"{v:,.0f}" if abs(v) >= 10 or float(v).is_integer() else f"{v:.2g}"


def pct(v, _=None):
    return f"{v:.0%}"


def _x(x):
    x = pd.Series(list(x))
    return x if pd.api.types.is_numeric_dtype(x) else pd.to_datetime(x)


def _at(v, x):
    return v if pd.api.types.is_numeric_dtype(x) else pd.Timestamp(v)


def _figure(title, subtitle, source, size, left=0.8, right=0.5, bottom=0.75, top=1.25, rows=1):
    """Margins are in inches, so the header looks the same on every chart size."""
    if not C:
        use()
    w, h = size
    fig, axes = plt.subplots(rows, 1, figsize=size, sharex=rows > 1, squeeze=False)
    fig.subplots_adjust(left=left / w, right=1 - right / w, bottom=bottom / h, top=1 - top / h, hspace=0.45)
    fig.text(0.3 / w, 1 - 0.3 / h, title, fontsize=16, fontweight="bold", va="top")
    fig.text(0.3 / w, 1 - 0.63 / h, subtitle, fontsize=11, color=C["ink3"], va="top")
    if source:
        fig.text(0.3 / w, 0.15 / h, source, fontsize=9, color=C["ink3"], va="bottom")
    return fig, axes[:, 0]


def _nice_top(top, steps=5):
    """An axis top that splits into `steps` round ticks, so gridlines line up across axes."""
    raw = max(top, 1e-12) / steps
    mag = 10 ** np.floor(np.log10(raw))
    return steps * mag * next(m for m in (1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10) if m * mag >= raw * 0.999)


def _line(ax, x, y, color, partial=False, lw=2, z=3):
    x, y = list(x), np.asarray(y, dtype=float)
    if partial and len(y) > 1:
        ax.plot(x[:-1], y[:-1], color=color, lw=lw, zorder=z)
        ax.plot(x[-2:], y[-2:], color=color, lw=lw, ls=(0, (2, 2)), zorder=z)
        ax.plot(x[-1:], y[-1:], "o", mfc=C["surface"], mec=color, mew=lw, ms=7, zorder=z + 1)
    else:
        ax.plot(x, y, color=color, lw=lw, zorder=z)


def _context(ax, x, events=(), shade=(), label=True):
    """Dashed verticals for releases, soft bands for periods worth pointing at."""
    for start, end in shade or ():
        ax.axvspan(_at(start, x), _at(end, x), color=C["shade"], lw=0, zorder=0)
    mid = x.iloc[0] + (x.iloc[-1] - x.iloc[0]) / 2
    for i, (when, name) in enumerate(events or ()):
        when = _at(when, x)
        ax.axvline(when, color=C["ink3"], lw=1, ls=(0, (4, 3)), zorder=1)
        if label:
            late = when > mid
            ax.annotate(name, (when, 1), xycoords=("data", "axes fraction"), xytext=(4 if late else -4, 5 + 14 * (i % 2)),
                        textcoords="offset points", ha="right" if late else "left", va="bottom", fontsize=10,
                        color=C["ink2"], zorder=6)


def _date_axis(ax, x):
    ax.grid(False, axis="x")
    ax.margins(x=0.02)
    if not pd.api.types.is_numeric_dtype(x):
        ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=4, maxticks=8))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d" if (x.max() - x.min()).days < 200 else "%b %Y"))


def _spread(values, gap):
    """Move end labels apart so none overlap."""
    order, out = np.argsort(values), np.array(values, dtype=float)
    for a, b in zip(order, order[1:]):
        out[b] = max(out[b], out[a] + gap)
    return out


def three_axis(x, series, title, subtitle="", source="", events=(), shade=(), partial=False, size=(12, 5.4)):
    """Two or three measures on one time axis, each with its own scale in its own colour.

    series: [(name, values)] or [(name, values, format)], left axis first. The last one is drawn heaviest.
    Every axis starts at zero and shares the gridlines. Lines crossing means nothing here: use it when the
    measures belong together (total, users, total per user), otherwise use bands().
    """
    if not 2 <= len(series) <= 3:
        raise ValueError("three_axis takes 2 or 3 series; use bands() for more")
    x = _x(x)
    fig, (ax,) = _figure(title, subtitle, source, size, right=0.8 * (len(series) - 1), top=1.75)
    axes = [ax] + [ax.twinx() for _ in series[1:]]
    if len(axes) == 3:
        axes[2].spines["right"].set_position(("outward", 56))
    for i, (a, s) in enumerate(zip(axes, series)):
        name, y, fmt = s if len(s) == 3 else (*s, short)
        top = _nice_top(np.nanmax(np.asarray(y, dtype=float)))
        last = i == len(series) - 1
        _line(a, x, y, C[ORDER[i]], partial, lw=2.8 if last else 1.8, z=4 if last else 3)
        a.set_ylim(0, top)
        a.set_yticks(np.linspace(0, top, 6))
        a.yaxis.set_major_formatter(FuncFormatter(fmt))
        a.tick_params(axis="y", colors=text_color(ORDER[i]), pad=6)
        a.grid(i == 0, axis="y")
        a.annotate(name, (0 if i == 0 else 1, 1), xycoords="axes fraction", va="bottom", fontsize=11,
                   xytext=(-34 if i == 0 else 6 + 56 * (i - 1), 12), textcoords="offset points",
                   color=text_color(ORDER[i]), fontweight="bold")
    _context(ax, x, events, shade)
    _date_axis(ax, x)
    return fig


def bands(x, series, title, subtitle="", source="", events=(), shade=(), partial=False, size=(12, 6.4)):
    """The same measures as stacked panels sharing the dates. Safer than three_axis when lines would cross."""
    x = _x(x)
    fig, axes = _figure(title, subtitle, source, size, right=0.9, top=1.35, rows=len(series))
    for i, (a, s) in enumerate(zip(axes, series)):
        name, y, fmt = s if len(s) == 3 else (*s, short)
        y = np.asarray(y, dtype=float)
        color = ORDER[i % len(ORDER)]
        _line(a, x, y, C[color], partial)
        top = _nice_top(np.nanmax(y), 2)
        a.set_ylim(0, top)
        a.set_yticks([0, top / 2, top])
        a.yaxis.set_major_formatter(FuncFormatter(fmt))
        a.set_title(name, fontsize=11, color=text_color(color), pad=6)
        a.annotate(fmt(y[-1]), (x.iloc[-1], y[-1]), xytext=(9, 0), textcoords="offset points", va="center",
                   color=text_color(color), fontweight="bold")
        _context(a, x, events, shade, label=i == 0)
        _date_axis(a, x)
    return fig


def trend(x, series, title, subtitle="", source="", focus=None, target=None, fmt=short, events=(), shade=(),
          partial=False, zero=True, size=(11, 5.2)):
    """Lines on one scale, labelled at their ends. focus = the one line in colour, the rest go gray.

    series: {name: values}. target: (value, label).
    """
    x = _x(x)
    fig, (ax,) = _figure(title, subtitle, source, size, right=1.9)
    ends, styles = [], []
    for i, (name, y) in enumerate(series.items()):
        muted = focus is not None and name != focus
        color = C["rest"] if muted else C["blue" if focus else ORDER[i % len(ORDER)]]
        words = C["ink3"] if muted else text_color("blue" if focus else ORDER[i % len(ORDER)])
        y = np.asarray(y, dtype=float)
        _line(ax, x, y, color, partial, lw=1.8 if muted else 2.6, z=3 if muted else 4)
        ends.append(y[-1])
        styles.append((f"{name}  {fmt(y[-1])}", words, "normal" if muted else "bold"))
    if zero:
        ax.set_ylim(0, _nice_top(max(ax.get_ylim()[1] * 0.96, target[0] if target else 0)))
    lo, hi = ax.get_ylim()
    for y, (label, words, weight) in zip(_spread(ends, (hi - lo) * 0.055), styles):
        ax.annotate(label, (1, y), xycoords=("axes fraction", "data"), xytext=(2, 0), textcoords="offset points",
                    va="center", color=words, fontweight=weight, annotation_clip=False)
    if target:
        ax.axhline(target[0], color=C["ink3"], lw=1.2, zorder=2)
        ax.annotate(target[1], (0, target[0]), xycoords=("axes fraction", "data"), xytext=(4, 4),
                    textcoords="offset points", fontsize=10, color=C["ink3"])
    ax.yaxis.set_major_formatter(FuncFormatter(fmt))
    _context(ax, x, events, shade)
    _date_axis(ax, x)
    return fig


def hbars(labels, values, title, subtitle="", source="", focus=None, fmt=short, notes=None, size=None):
    """Ranked bars with the value at the end. focus = label(s) in blue. notes = "n = 420" per bar."""
    labels, values = list(labels), list(values)
    focus = {focus} if isinstance(focus, str) else set(focus or labels)
    fig, (ax,) = _figure(title, subtitle, source, size or (10, 2 + 0.48 * len(labels)), left=2.3, right=1.7, top=1.1,
                         bottom=0.5)
    ax.barh(labels, values, height=0.62, color=[C["blue"] if l in focus else C["rest"] for l in labels])
    for i, (label, v) in enumerate(zip(labels, values)):
        ax.annotate(fmt(v), (max(v, 0), i), xytext=(6, 0), textcoords="offset points", va="center",
                    fontweight="bold" if label in focus else "normal")
        if notes:
            ax.annotate(notes[i], (max(v, 0), i), xytext=(12 + 7.5 * len(fmt(v)), 0), textcoords="offset points",
                        va="center", fontsize=10, color=C["ink3"])
    ax.invert_yaxis()
    ax.grid(False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", colors=C["ink2"])
    return fig


def funnel(steps, counts, title, subtitle="", source="", size=None):
    """A bar per step as a share of the first, with step-to-step conversion. The weakest step is red."""
    counts = np.asarray(counts, dtype=float)
    share, step = counts / counts[0], counts[1:] / counts[:-1]
    worst = int(np.argmin(step)) + 1
    fig, (ax,) = _figure(title, subtitle, source, size or (10, 2 + 0.72 * len(steps)), left=2.3, right=1.9, top=1.1,
                         bottom=0.5)
    ax.barh(range(len(steps)), 1, height=0.56, color=C["shade"])
    ax.barh(range(len(steps)), share, height=0.56, color=C["blue"])
    ax.set_yticks(range(len(steps)), steps)
    for i, n in enumerate(counts):
        ax.annotate(f"{n:,.0f}  ·  {share[i]:.0%}", (1, i), xytext=(10, 0), textcoords="offset points", va="center",
                    fontweight="bold")
        if i:
            bad = i == worst
            ax.annotate(f"{step[i - 1]:.0%} continue" + ("  · biggest drop" if bad else ""), (0, i - 0.5),
                        xytext=(4, 0), textcoords="offset points", va="center", fontsize=10,
                        color=text_color("bad") if bad else C["ink3"], fontweight="bold" if bad else "normal")
    ax.set_xlim(0, 1)
    ax.invert_yaxis()
    ax.grid(False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", colors=C["ink2"])
    return fig


def cohort_heatmap(table, title, subtitle="", source="", sizes=None, fmt=pct, size=None):
    """Retention triangle. table: DataFrame, a row per cohort, a column per period; NaN = has not happened yet."""
    v = table.to_numpy(dtype=float)
    fig, (ax,) = _figure(title, subtitle, source, size or (11, 2.1 + 0.44 * len(table)), left=1.9, top=1.45,
                         bottom=0.5)
    cmap = LinearSegmentedColormap.from_list("blue", [C["shade"], C["blue"]]).with_extremes(bad=C["surface"])
    # Period 0 is 100% by definition and would wash out the rest of the scale.
    rest = v[:, 1:] if v.shape[1] > 1 and np.nanmin(v[:, 0]) >= 0.999 else v
    top = np.nanmax(rest)
    ax.pcolormesh(np.ma.masked_invalid(v), cmap=cmap, vmin=0, vmax=top, edgecolors=C["surface"], linewidth=2)
    for r, c in zip(*np.where(~np.isnan(v))):
        r_, g_, b_ = to_rgb(cmap(min(v[r, c] / top, 1.0)))
        dark_cell = 0.299 * r_ + 0.587 * g_ + 0.114 * b_ < 0.55
        ax.text(c + 0.5, r + 0.5, fmt(v[r, c]), ha="center", va="center", fontsize=10,
                color="#ffffff" if dark_cell else "#141413")
    names = [f"{i}  ({n:,})" for i, n in zip(table.index, sizes)] if sizes is not None else table.index
    ax.set_yticks(np.arange(len(table)) + 0.5, names)
    ax.set_xticks(np.arange(v.shape[1]) + 0.5, table.columns)
    ax.xaxis.tick_top()
    ax.invert_yaxis()
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    return fig


def waterfall(start, changes, end_label, title, subtitle="", source="", fmt=short, size=(11, 5.2)):
    """What moved a number. start: (label, value), changes: [(label, delta)]. The end is their sum."""
    names = [start[0], *[n for n, _ in changes], end_label]
    deltas = [d for _, d in changes]
    level = np.cumsum([start[1], *deltas])
    fig, (ax,) = _figure(title, subtitle, source, size)
    ax.bar([0, len(names) - 1], [start[1], level[-1]], width=0.6, color=C["blue"])
    ax.bar(range(1, len(names) - 1), deltas, bottom=level[:-1], width=0.6,
           color=[C["good"] if d >= 0 else C["bad"] for d in deltas])
    for i, y in enumerate(level):
        ax.plot([i + 0.3, i + 0.7], [y, y], color=C["ink3"], lw=1)
    tops = [start[1], *np.maximum(level[:-1], level[1:]), level[-1]]
    words = [fmt(start[1]), *[("+" if d >= 0 else "−") + fmt(abs(d)) for d in deltas], fmt(level[-1])]
    for i, (y, w) in enumerate(zip(tops, words)):
        ax.annotate(w, (i, y), xytext=(0, 5), textcoords="offset points", ha="center", fontweight="bold")
    ax.set_xticks(range(len(names)), names)
    ax.set_ylim(0, max(tops) * 1.1)
    ax.grid(False)
    ax.set_yticks([])
    return fig


def lift_ci(labels, lift, low, high, title, subtitle="", source="", fmt=lambda v: f"{v:+.1%}", size=None):
    """A/B result per segment with its interval. Gray = the interval includes zero, so no call yet."""
    lift, low, high = (np.asarray(a, dtype=float) for a in (lift, low, high))
    fig, (ax,) = _figure(title, subtitle, source, size or (10, 2.2 + 0.5 * len(lift)), left=2.3, right=2.6, top=1.1)
    ax.axvline(0, color=C["ink3"], lw=1.2, zorder=1)
    for i in range(len(lift)):
        name = "good" if low[i] > 0 else "bad" if high[i] < 0 else None
        color = C[name] if name else C["rest"]
        ax.plot([low[i], high[i]], [i, i], color=color, lw=3, zorder=2)
        ax.plot(lift[i], i, "o", color=color, mec=C["surface"], mew=2, ms=11, zorder=3)
        ax.annotate(f"{fmt(lift[i])}  ({fmt(low[i])} to {fmt(high[i])})", (1, i), xycoords=("axes fraction", "data"),
                    xytext=(10, 0), textcoords="offset points", va="center",
                    color=text_color(name) if name else C["ink3"], fontweight="bold" if name else "normal")
    ax.set_yticks(range(len(lift)), labels)
    ax.set_ylim(len(lift) - 0.5, -0.5)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:+.0%}" if v else "0"))
    ax.grid(False, axis="y")
    ax.tick_params(axis="y", colors=C["ink2"])
    return fig


def save(fig, path, dpi=200):
    """Write the PNG at slide quality and close the figure."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi)
    plt.close(fig)
    return path


use()
