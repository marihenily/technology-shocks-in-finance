"""Rebuild intervals and verify published contrasts from aggregate coefficients."""
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parent
SAMPLES = ("original", "team")
PERIODS = ("pre", "reference", "year_1", "year_2", "year_3")


def rows(name):
    with (ROOT / "results" / (name + ".csv")).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def interval(row):
    effect, se = float(row["estimate_pp"]), float(row["se_pp"])
    check(math.isfinite(effect) and math.isfinite(se) and se > 0, "Invalid coefficient or SE")
    return effect, effect - 1.96 * se, effect + 1.96 * se


def check_estimates(estimates):
    check(len(estimates) == 13, "Missing or duplicate model")
    for row in estimates.values():
        interval(row)
    for prefix in ("", "team_"):
        gap = estimates["team" if prefix else "main"]
        sw, other = (estimates[prefix + name] for name in ("software", "other"))
        for key in ("workplace_months", "parents", "employers"):
            check(gap[key] == sw[key] == other[key], "Inconsistent samples")
        diff = float(sw["estimate_pp"]) - float(other["estimate_pp"])
        check(math.isclose(diff, float(gap["estimate_pp"]), abs_tol=1e-8), "Gap mismatch")


def check_timing(annual, monthly, contrast, full):
    calendar = [f"{y}-{m:02}" for y in range(2021, 2026) for m in range(1, 13)]
    check([r["month"] for r in monthly] == calendar, "Unexpected calendar or missing month")
    check([r["period"] for r in annual] == list(PERIODS), "Unexpected annual periods")
    check(sum(int(r["workplace_months"]) for r in monthly) == int(full["workplace_months"]),
          "Monthly count mismatch")
    for row in monthly:
        month = row["month"]
        ref = "2021-12" if month.endswith("-12") else "2022" + month[4:]
        check(row["reference_month"] == ref, "Wrong calendar-month reference")
        if month == ref:
            check(row["estimate_pp"] == row["se_pp"] == "", "Reference must be blank")
        else:
            interval(row)
    for row, start, stop in zip(annual, (0, 11, 23, 35, 47), (11, 23, 35, 47, 59)):
        check(row["start"] == calendar[start] and row["end"] == calendar[stop-1], "Wrong window")
        cells = sum(int(m["workplace_months"]) for m in monthly[start:stop])
        check(cells == int(row["workplace_months"]), "Annual count mismatch")
        if row["period"] == "reference":
            check(row["estimate_pp"] == row["se_pp"] == "", "Reference must be blank")
        else:
            interval(row)
    first, second, third = (float(r["estimate_pp"]) for r in annual[-3:])
    difference = (second + third) / 2 - first
    check(math.isclose(difference, float(contrast["late_minus_first_pp"]), abs_tol=1e-8),
          "Annual contrast mismatch")
    leads = sum(m["month"] < "2021-12" for m in monthly)
    check(int(contrast["wald_df"]) == leads and 0 <= float(contrast["joint_pre_p"]) <= 1,
          "Check the joint pre-release test")
    # Use the archived SE for the contrast. The yearly estimates are correlated.
    return interval(dict(estimate_pp=difference, se_pp=contrast["late_minus_first_se_pp"]))


def report(label, result):
    b, lo, hi = result
    print(f"{label:<24} {b:+7.2f}  [{lo:+.2f}, {hi:+.2f}]")


def main():
    estimates = {r["model"]: r for r in rows("estimates")}
    check_estimates(estimates)
    print("Changes in percentage points with pointwise 95% confidence intervals")
    for name, row in estimates.items():
        report(name, interval(row))
    for sample, key in zip(SAMPLES, ("main", "team")):
        annual, monthly, tests = [[row for row in rows(table) if row["sample"] == sample]
                                  for table in ("annual", "monthly", "contrasts")]
        contrast, = tests
        late = check_timing(annual, monthly, contrast, estimates[key])
        print(f"\n{sample} sample, relative to Dec 2021 – Nov 2022")
        for r in annual:
            if r["period"] != "reference":
                report(r["period"], interval(r))
        report("Mean of years 2–3 vs 1", late)
        print(f"Reported joint test of 11 earlier months, p = {float(contrast['joint_pre_p']):.3f}")


if __name__ == "__main__":
    main()
