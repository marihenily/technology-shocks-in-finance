"""Estimate the software staffing model on simulated job starts."""

import numpy as np
import pandas as pd
from scipy.linalg import qr
from statsmodels.api import OLS


def simulate_counts():
    rng = np.random.default_rng(42)
    parents = np.arange(48)
    workplaces = pd.DataFrame({
        "workplace": np.arange(2 * len(parents)),
        "parent": np.repeat(parents, 2),
        "country": np.repeat((parents // 2) % 2, 2),
        "fintech": np.repeat(parents % 2, 2),
        "starting_size": np.tile(["small", "large"], len(parents)),
        "parent_shift": np.repeat(rng.normal(0, 0.025, len(parents)), 2),
    })
    months = pd.DataFrame({"month": pd.period_range("2021-01", "2023-12", freq="M")})
    counts = workplaces.merge(months, how="cross")
    after = counts["month"] >= pd.Period("2022-12", freq="M")
    # Give the simulated FinTech software share a five-point post-release shift.
    software_share = 0.35 + (0.05 * counts["fintech"] + counts["parent_shift"]) * after
    counts["software_starts"] = rng.integers(0, 90, len(counts))
    counts["other_starts"] = rng.integers(0, 140, len(counts))
    counts["lower_software"] = rng.binomial(counts["software_starts"], software_share)
    counts["lower_other"] = rng.binomial(counts["other_starts"], 0.30)
    return counts.drop(columns="parent_shift")


def build_panel(counts):
    has_both = (counts["software_starts"] > 0) & (counts["other_starts"] > 0)
    panel = counts.loc[has_both].copy()
    software_share = panel["lower_software"] / panel["software_starts"]
    other_share = panel["lower_other"] / panel["other_starts"]
    panel["gap_pp"] = 100 * (software_share - other_share)
    after = panel["month"] >= pd.Period("2022-12", freq="M")
    panel["fintech_after"] = panel["fintech"] * after
    return panel


def estimate(panel):
    month = panel["month"].astype(str)
    fixed_effects = pd.DataFrame({
        "workplace": panel["workplace"].astype(str),
        "country_month": panel["country"].astype(str) + "_" + month,
        "sector_season": panel["fintech"].astype(str) + "_" + month.str[-2:],
        "size_month": panel["starting_size"] + "_" + month,
    })
    dummies = pd.get_dummies(fixed_effects, dtype=float)

    # Some fixed effects overlap. Use an independent set of columns so the
    # small-sample cluster correction uses the model's actual parameter count.
    r, order = qr(dummies.to_numpy(), mode="r", pivoting=True)
    diagonal = np.abs(r.diagonal())
    tolerance = diagonal[0] * max(dummies.shape) * np.finfo(float).eps
    rank = np.count_nonzero(diagonal > tolerance)
    design = dummies.iloc[:, order[:rank]].copy()
    design["fintech_after"] = panel["fintech_after"]

    return OLS(panel["gap_pp"], design, hasconst=True).fit(
        cov_type="cluster", cov_kwds={"groups": panel["parent"]}, use_t=True
    )


def main():
    panel = build_panel(simulate_counts())
    fit = estimate(panel)
    effect = fit.params["fintech_after"]
    se = fit.bse["fintech_after"]
    lower, upper = fit.conf_int().loc["fintech_after"]

    print("Simulated data")
    print(f"Workplace-months: {len(panel):,} across {panel['parent'].nunique()} parent groups")
    print(f"FinTech × after: {effect:+.2f} pp (parent-clustered SE {se:.2f} pp)")
    print(f"95% confidence interval: [{lower:+.2f}, {upper:+.2f}] pp")


if __name__ == "__main__":
    main()
