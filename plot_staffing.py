"""Plot staffing estimates and approximate 95% confidence intervals from a CSV."""

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="CSV with specification, estimate_pp and clustered_se_pp")
    parser.add_argument("output", nargs="?", type=Path, default=Path("staffing.png"))
    args = parser.parse_args()

    with args.input.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        parser.error("The CSV needs at least one estimate.")

    try:
        labels = [row["specification"] for row in rows]
        estimates = [float(row["estimate_pp"]) for row in rows]
        standard_errors = [float(row["clustered_se_pp"]) for row in rows]
    except (KeyError, ValueError, TypeError):
        parser.error("Use the expected column names and enter numbers for estimates and standard errors.")
    if not all(math.isfinite(value) for value in estimates + standard_errors) or min(standard_errors) < 0:
        parser.error("Estimates must be finite and standard errors must be finite and nonnegative.")

    positions = range(len(rows))
    half_widths = [1.96 * error for error in standard_errors]
    figure, axis = plt.subplots(figsize=(7, max(2.4, 0.45 * len(rows) + 1)))
    axis.axvline(0, color="0.55", linewidth=0.8)
    axis.errorbar(estimates, positions, xerr=half_widths, fmt="o", color="#124c58", capsize=3)
    axis.set_yticks(positions, labels)
    axis.invert_yaxis()
    axis.set_xlabel("Estimate (percentage points)")
    axis.set_title("Approximate 95% confidence intervals")
    axis.spines[["top", "right"]].set_visible(False)
    figure.savefig(args.output, dpi=180, bbox_inches="tight")
    plt.close(figure)


if __name__ == "__main__":
    main()
