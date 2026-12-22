"""DIR1's coverage diagnosis and the statistical arm's build path (repo 2.34.0). The audit week is a fixed reproducibility check on
the collector's append-only records; everything else is synthetic."""
import copy
import datetime as dt
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lab.data import Store                                # noqa: E402
from research_tools import dir1_artifact as A             # noqa: E402
from research_tools import dir1_coverage as V             # noqa: E402
from research_tools import dir1_runner as RN              # noqa: E402
from research_tools import directional as D               # noqa: E402

H, MIN = 3_600_000, 60_000
END = int(dt.datetime(2026, 12, 22, tzinfo=dt.timezone.utc).timestamp() * 1000)
PROTO = json.loads(V.PROTOCOL.read_text())


class AuditWeek(unittest.TestCase):
    """Dec 15-21 2026, 168 hours: what the external audit measured with scripts/dir1_shadow.py at 81fa31ca."""

    @classmethod
    def setUpClass(cls):
        cls.store = Store(ROOT, cutoff=END + H)
        cls.rows = V.table(cls.store, END - 168 * H, END)
        cls.s = V.summary(cls.rows)

    def test_the_baseline_is_reproduced(self):
        self.assertEqual((self.s["scheduled"], self.s["eligible"]), (168, 6))
        self.assertEqual({k: v["p50"] for k, v in self.s["age_s"].items()}, {"perp_window": 1020, "depth": 1814, "oi": 1200})
        self.assertTrue(self.s["pause_rule"]["would_pause"]); self.assertEqual(self.s["pause_rule"]["windows"], 145)

    def test_one_load_agrees_with_the_runners_own_panel(self):
        src = RN.PanelSource(ROOT)
        for r in (self.rows[0], next(x for x in self.rows if x["eligible"]), self.rows[-1]):
            row, _ = src.row_at(r["decision_ms"])
            self.assertEqual(V.judge(row, PROTO)["ages_s"], r["ages_s"]); self.assertEqual(V.judge(row, PROTO)["eligible"], r["eligible"])

    def test_every_unavailable_hour_has_a_named_cause(self):
        self.assertTrue(all(r["causes"] for r in self.rows if not r["eligible"]))
        self.assertGreater(self.s["causes"]["prices-after-decision"], 100)
        # the newest book was usable every time; the frozen rule took it three times
        self.assertEqual(sum(bool(r["newest_depth"]) for r in self.rows), 168)
        self.assertLess(sum(r["newest_depth"]["used"] for r in self.rows), 10)

    def test_no_offset_of_the_grid_escapes(self):
        c = V.clocks(self.store, END - 168 * H, END)
        self.assertEqual(set(c), {":00", ":15", ":30", ":45"}); self.assertTrue(all(v["eligible"] <= 10 for v in c.values()))


class Verdict(unittest.TestCase):
    def rows(self, n):
        return [{"decision_utc": f"h{i}", "decision_ms": i, "eligible": False} for i in range(n)]

    def slots(self, n, bad=(), missing=(), basis="first verified read-back from the shadow branch"):
        return {i: {"decision_ms": i, "eligible": i not in bad, "available_s_before": 40.0, "availability_basis": basis, "ages_s": {"ret_1h_bp": 600, "flow_per_depth": 150, "d_oi_1h_pct": 600},
                    "capture_state": "captured", "reasons": [], "baseline": {"published_s_after": 12.0}} for i in range(n) if i not in missing}

    def test_a_clean_week_is_ready_for_review_only(self):
        r = V.candidate(self.rows(168), self.slots(168, bad=(5, 60)))
        self.assertEqual((r["candidate_eligible"], r["verdict"]), (166, "ready for a registration review"))

    def test_a_good_average_does_not_hide_a_bad_day(self):
        r = V.candidate(self.rows(168), self.slots(168, bad=range(70, 78)))                 # 95% over the week, 33% lost in one day
        self.assertGreater(r["candidate_eligible"] / 168, 0.95); self.assertTrue(r["pause_rule"]["would_pause"]); self.assertIn("rolling 24 h", r["verdict"])

    def test_missing_slots_count_against_it(self):
        r = V.candidate(self.rows(168), self.slots(168, missing=range(10, 16)))
        self.assertEqual((r["candidate_missed"], r["scheduled"], len(r["slots"])), (6, 168, 168)); self.assertTrue(r["pause_rule"]["would_pause"])

    def test_a_rehearsal_or_a_short_window_is_never_ready(self):
        self.assertIn("not a verified read-back", V.candidate(self.rows(168), self.slots(168, basis="local write time"))["verdict"])
        self.assertIn("20 of 168", V.candidate(self.rows(20), self.slots(20))["verdict"])

    def test_the_pause_rule_is_strictly_above_twenty_percent(self):
        self.assertFalse(V.pause([True] * 20 + [False] * 4)["would_pause"]); self.assertTrue(V.pause([True] * 19 + [False] * 5)["would_pause"])
        self.assertFalse(V.pause([False] * 10)["would_pause"]); self.assertIsNotNone(V.pause([False] * 10)["note"])


def history(d, days=9, poison=None):
    """A stored history with every input fresh. `poison`: change prices from this instant on."""
    base = Path(d)
    t0 = int(dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)
    n = days * 1440
    px = lambda i: 50_000 + 400 * math.sin(i / 97) + 250 * math.sin(i / 31) + (0 if poison is None or t0 + i * MIN < poison else 5_000 * math.sin(i / 11))   # noqa: E731
    bars, snaps, oi = [], [], []
    for i in range(0, n, 5):
        b = [[t0 + k * MIN, px(k), max(px(k), px(k + 1)) + 1, min(px(k), px(k + 1)) - 1, px(k + 1), 10.0, 5e5, 3, 5.0 + 4 * math.sin(k / 53), 2e5] for k in range(i, i + 5)]
        at = t0 + (i + 5) * MIN + 500
        bars.append({"t": b[0][0], "t_last": b[-1][0], "observed_at": at, "fields": ["t", "o", "h", "l", "c", "v", "qv", "n", "tbv", "tbqv"], "bars": b})
        snaps.append({"t": at - 1000, "observed_at": at, "depth_binance_usdt": {"st": "ok", "t_event": at - 1000, "bid_btc_25": 80 + 20 * math.sin(i / 71), "ask_btc_25": 90.0}})
        oi.append({"t": t0 + i * MIN, "observed_at": at, "f": {"sumOpenInterest": 1e5 + 900 * math.sin(i / 211), "sumOpenInterestValue": 5e9}})
    for path, rows in (("data/prices/binance_klines_1m_BTCUSDT_perp", bars), ("data/snap", snaps), ("data/series/binance_openInterestHist_5m", oi)):
        (base / path).mkdir(parents=True, exist_ok=True)
        (base / path / "2026-11.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return t0


class StatisticalArm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.t0 = history(cls.tmp.name)
        cls.cut = cls.t0 + 7 * 24 * H
        cls.b = A.build(Store(cls.tmp.name, cutoff=cls.cut), cls.t0, cls.cut)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_it_is_a_candidate_with_a_full_identity(self):
        self.assertEqual(A.problems(self.b), [])
        self.assertTrue(self.b["status"].startswith("candidate")); self.assertGreaterEqual(self.b["rows"]["used"], A.MIN_ROWS)
        for k in ("model", "sha256", "protocol_sha256", "panel", "transform", "window_utc"):
            self.assertTrue(self.b[k])
        self.assertFalse({"brier", "auc", "accuracy", "score"} & set(json.dumps(self.b).lower().replace('"', " ").split()))

    def test_nothing_after_the_cutoff_can_reach_it(self):
        with tempfile.TemporaryDirectory() as d:
            history(d, poison=self.cut)                                               # another future, the same past
            self.assertEqual(A.build(Store(d, cutoff=self.cut), self.t0, self.cut), self.b)
        with self.assertRaisesRegex(ValueError, "past the training cutoff"):
            A.build(Store(self.tmp.name, cutoff=self.cut + 1), self.t0, self.cut)

    def test_a_target_that_matures_after_the_cutoff_never_trains(self):
        rows, lab, _ = A.training(Store(self.tmp.name, cutoff=self.cut), self.t0, self.cut, PROTO)
        self.assertLess(max(x["label_available"] for x in lab), self.cut)
        self.assertLessEqual(rows[-1]["t"], self.cut - 240 * MIN - 660_000)
        x = lab[0]; self.assertEqual((x["from_t"] - x["t"], x["to_t"] - x["from_t"]), (660_000, 240 * MIN))    # the protocol's common target

    def test_the_rebuild_is_identical_and_tampering_is_refused(self):
        at = lambda c: Store(self.tmp.name, cutoff=c)                                 # noqa: E731
        self.assertEqual(A.verify(self.b, at), [])
        bad = copy.deepcopy(self.b); bad["artifact"]["coef"][0] += 1
        self.assertTrue(A.problems(bad))
        bad = copy.deepcopy(self.b); bad["rows"]["last_target_available_utc"] = bad["window_utc"][1]
        bad["sha256"] = A.E.content_sha256({k: v for k, v in bad.items() if k != "sha256"})
        self.assertIn("a training target became available at or after the cutoff", A.problems(bad))
        with tempfile.TemporaryDirectory() as d:
            history(d, poison=self.t0 + 24 * H)
            self.assertIn("another bundle", A.verify(self.b, lambda c: Store(d, cutoff=c))[0])

    def test_the_folded_artifact_gives_the_scaled_models_answer(self):
        rows, _, _ = A.training(Store(self.tmp.name, cutoff=self.cut), self.t0, self.cut, PROTO)
        arm, tf, sc = D.statistical_arm(self.b["artifact"], self.b["window_utc"][1]), self.b["transform"]["params"], self.b["standardized"]
        for r in rows[::97]:
            z = sc["intercept"] + sum(c * (r["features"][k] - tf[k]["mean"]) / tf[k]["sd"] for c, k in zip(sc["coef"], self.b["artifact"]["features"]))
            self.assertAlmostEqual(arm(r["features"], 1)[0]["p_up"], 1 / (1 + math.exp(-z)), places=4)

    def test_too_few_rows_is_refused(self):
        with self.assertRaisesRegex(ValueError, "training rows"):
            A.build(Store(self.tmp.name, cutoff=self.t0 + 24 * H), self.t0, self.t0 + 24 * H)


if __name__ == "__main__":
    unittest.main()
