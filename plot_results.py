"""Plot the archived estimates. Requires Matplotlib."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from check_results import ROOT, interval, rows

INK, WINE, TEAL, PAPER = "#292321", "#80213e", "#106355", "#fbf9f4"
GREY, GRID = "#615b55", "#d9d3ca"
plt.rcParams.update({"text.color":INK, "axes.facecolor":PAPER, "figure.facecolor":PAPER, 
                     "xtick.color":GREY, "ytick.color":GREY, "font.size":11})


def label(number):
    return f"{number:+.2f}".replace("-", "−")


def panel(title, subtitle, filename, data, names):
    fig = plt.figure(figsize=(10.5, 1.65 + len(names)*0.55))
    fig.text(.035, .88, title, size=19, family="serif")
    fig.text(.035, .79, subtitle, color=GREY)
    ax = fig.add_axes([.345, .14, .37, .57])
    ax.set_xlim(-19, 7)
    ax.set_ylim(len(names)-.5, -.5)
    ax.set_xticks([-15, -10, -5, 0, 5])
    ax.set_yticks([])
    ax.tick_params(length=0, pad=8)
    ax.spines[:].set_visible(False)
    ax.grid(axis="x", color=GRID, lw=.7)
    ax.axvline(0, color=GREY, lw=1.1)
    for i, (key, name) in enumerate(names):
        b, lo, hi = interval(data[key])
        color = WINE if not (lo < 0 < hi) else TEAL
        ax.text(-.84, i, name, va="center", transform=ax.get_yaxis_transform(), size=11.4)
        ax.plot([lo, hi], [i, i], color=color, lw=2.2)
        ax.plot(b, i, "o", color=color, ms=8)
        ax.text(1.05, i, label(b), va="center", color=color, weight="bold", 
                transform=ax.get_yaxis_transform())
        ax.text(1.27, i, f"[{label(lo)}, {label(hi)}]", va="center", 
                transform=ax.get_yaxis_transform(), size=10, color=GREY)
    fig.savefig(ROOT / filename, dpi=135)
    plt.close(fig)


def monthly():
    fig = plt.figure(figsize=(10.5, 4.7))
    fig.text(.045, .89, "How much did each month differ from its reference?", size=18, family="serif")
    fig.text(.045, .81, "Change in the junior share gap at fintechs relative to banks, percentage points", color=GREY)
    ax = fig.add_axes([.085, .14, .87, .61])
    ax.set_xlim(-.5, 59.5)
    ax.set_ylim(-70, 50)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=.7)
    ax.axvspan(10.5, 22.5, color="#ece6da")
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(22.5, ls="--", color=WINE, lw=1.2)
    ax.set_xticks([0, 11, 23, 35, 47, 59], 
                  ["Jan 2021", "Dec 2021", "Dec 2022", "Dec 2023", "Dec 2024", "Dec 2025"])
    ax.tick_params(length=0, pad=8)
    ax.text(16.5, 19, "Reference\nmonths", ha="center", color=GREY, size=10)
    ax.text(23.3, 39, "Dec 2022", size=10, color=WINE)
    for i, row in enumerate(r for r in rows("monthly") if r["sample"] == "original"):
        if not row["estimate_pp"]:
            continue
        b, lo, hi = interval(row)
        col = TEAL if i < 11 else WINE
        ax.vlines(i, lo, hi, color=col, lw=1.35, alpha=.72)
        ax.plot(i, b, "o", ms=4, color=col)
    fig.savefig(ROOT / "monthly.png", dpi=135)
    plt.close(fig)


if __name__ == "__main__":
    panel("The largest estimated decline came in year two", 
          "Fintechs relative to banks, percentage points from the Dec 2021 – Nov 2022 baseline. 95% intervals.", 
          "annual.png", {r["period"]:r for r in rows("annual") if r["sample"] == "original"}, 
          [("pre", "Jan – Nov 2021"), ("year_1", "Dec 2022 – Nov 2023"), 
           ("year_2", "Dec 2023 – Nov 2024"), ("year_3", "Dec 2024 – Nov 2025")])
    panel("What changes the estimate?", 
          "Change at fintechs relative to banks, percentage points with 95% intervals", 
          "sensitivity.png", {r["model"]:r for r in rows("estimates")}, 
          [("main", "Main estimate"), ("team", "Software team in Jan 2022"), 
           ("non_it", "Compare with non-IT jobs"), ("no_size", "Omit size controls"), 
           ("short", "One year on each side"), ("trend", "Separate fintech trend"), 
           ("title", "Junior titles instead of ranks")])
    monthly()
