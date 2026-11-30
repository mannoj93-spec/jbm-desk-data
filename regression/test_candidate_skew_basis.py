"""candidate_skew_basis (prepared, not registered): abstentions, alignment, training-only transforms and the
dependence-aware evaluation, on synthetic inputs only. No real outcome is computed here."""
import random
import unittest

from research_tools import candidate_skew_basis as C

T = 1_796_000_000_000 // 14_400_000 * 14_400_000
M = 60_000


def rr(ms, v, ok=True):
    return {"observed_ms": ms, "value": v, "eligible": ok}


class Candidate(unittest.TestCase):
    def test_a_complete_aligned_input_gives_x(self):
        f = C.feature(T, rr(T - 5 * M, 2.0), rr(T - 245 * M, 1.0), {"close_ms": T, "close": 100.05}, {"close_ms": T, "close": 100.0})
        self.assertEqual(f["state"], "ok")
        self.assertAlmostEqual(f["x"], 1.0)
        f = C.feature(T, rr(T - 5 * M, 2.0), rr(T - 245 * M, 1.0), {"close_ms": T, "close": 99.95}, {"close_ms": T, "close": 100.0})
        self.assertAlmostEqual(f["x"], -1.0)                                   # basis negative: sign flips

    def test_every_abstention_is_named_and_nothing_is_filled(self):
        p, s = {"close_ms": T, "close": 100.05}, {"close_ms": T, "close": 100.0}
        cases = [(rr(T + M, 2.0), rr(T - 245 * M, 1.0), p, s, "after the decision"),
                 (rr(T - 40 * M, 2.0), rr(T - 280 * M, 1.0), p, s, "older than 30 min"),
                 (rr(T - 5 * M, 2.0), rr(T - 60 * M, 1.0), p, s, "3h50m-4h10m"),
                 (rr(T - 5 * M, 2.0, False), rr(T - 245 * M, 1.0), p, s, "ineligible"),
                 (rr(T - 5 * M, 2.0), rr(T - 245 * M, 1.0), None, s, "minute missing"),
                 (rr(T - 5 * M, 2.0), rr(T - 245 * M, 1.0), {"close_ms": T, "close": 100.001}, s, "sign undefined")]
        for a, b, pp, ss, why in cases:
            f = C.feature(T, a, b, pp, ss)
            self.assertEqual(f["state"], "abstain", why)
            self.assertIsNone(f["x"])
            self.assertTrue(any(why in r for r in f["reasons"]), (why, f["reasons"]))

    def test_transforms_use_training_values_only(self):
        rng = random.Random(1)
        train = [rng.gauss(0, 1) for _ in range(60)]
        t = C.fit_transform(train)
        test = [x + 100 for x in train]                                       # a shifted test set cannot move the fit
        self.assertEqual(C.fit_transform(train), t)
        self.assertEqual(C.apply_transform(test[0], t), 4.0)                  # clipped, not re-centred
        with self.assertRaises(ValueError):
            C.fit_transform(train[:10])

    def test_evaluation_is_blocked_by_week_and_costed(self):
        rng = random.Random(2)
        t = C.fit_transform([rng.gauss(0, 1) for _ in range(60)])
        day = 86_400_000
        test = [{"decision_ms": T + k * day, "x": rng.gauss(0, 1), "y": rng.gauss(0, 0.02)} for k in range(70)]
        r = C.evaluate(test, t, resamples=500)
        self.assertEqual((r["n"], r["blocks"], r["state"]), (70, 11, "evaluated"))
        self.assertLess(r["ci90"][0], r["ci90"][1])
        net, w = C.net_return(2.0, 0.01, prev_w=0.0)
        self.assertAlmostEqual(net, 1.0 * 0.01 - 1.0 * 6 / 1e4)

    def test_the_spec_is_frozen_and_hashable(self):
        self.assertEqual(len(C.spec_sha256()), 64)
        self.assertIn("not registered", C.SPEC["status"])


if __name__ == "__main__":
    unittest.main()
