"""Tests for the public aggregate results, independent of plotting libraries."""
import math
import unittest
from check_results import check_estimates, check_timing, interval, rows


class TestResults(unittest.TestCase):
    def setUp(self):
        self.est = {r["model"]: r for r in rows("estimates")}
        self.annual = rows("annual")
        self.monthly = rows("monthly")
        self.tests = rows("contrasts")

    def test_paper(self):
        check_estimates(self.est)
        self.assertEqual([round(x, 2) for x in interval(self.est["main"])],
                         [-6.81, -11.70, -1.92])
        for key, t in zip(("software", "other", "main"), (-4.15, -1.91, -2.73)):
            r = self.est[key]
            self.assertEqual(round(float(r["estimate_pp"]) / float(r["se_pp"]), 2), t)
            self.assertEqual([r[k] for k in ("workplace_months", "employers", "parents")],
                             ["15641", "1040", "824"])

    def test_changed_outcome(self):
        self.est["other"]["estimate_pp"] = "0"
        with self.assertRaises(ValueError):
            check_estimates(self.est)

    def test_trend_and_title(self):
        for key in ("trend", "title"):
            _, lo, hi = interval(self.est[key])
            self.assertLess(lo, 0)
            self.assertGreater(hi, 0)
        self.assertEqual(self.est["title"]["workplace_months"], "7455")

    def timing(self, sample, key):
        annual, monthly, tests = [[r for r in data if r["sample"] == sample]
                                  for data in (self.annual, self.monthly, self.tests)]
        self.assertEqual(len(tests), 1)
        return check_timing(annual, monthly, tests[0], self.est[key])

    def test_yearly_contrasts(self):
        for sample, key, expected in (("original", "main", [-5.84, -10.95, -.72]),
                                      ("team", "team", [-5.53, -10.64, -.42])):
            self.assertEqual([round(x, 2) for x in self.timing(sample, key)], expected)

    def test_wrong_reference(self):
        self.monthly[0]["reference_month"] = "2021-12"
        with self.assertRaises(ValueError):
            self.timing("original", "main")

    def test_missing_month(self):
        self.monthly.pop()
        with self.assertRaises(ValueError):
            self.timing("team", "team")

    def test_wald_probability(self):
        # Chi-square survival function for odd degrees of freedom by recurrence.
        for r in self.tests:
            df = int(r["wald_df"])
            self.assertEqual(df, 11)
            x = float(r["wald_statistic"]) / 2
            prob = math.erfc(math.sqrt(x))
            for k in range(df // 2):
                prob += math.exp(-x) * x ** (k + .5) / math.gamma(k + 1.5)
            self.assertAlmostEqual(prob, float(r["joint_pre_p"]), places=10)


if __name__ == "__main__":
    unittest.main()
