"""B1 inside the range job (repo 2.33.0): its place in the workflow, the wait for RC1D, and what a slow or failing
passenger can do to the primary. The real job functions run on a real RC1D batch; time is simulated."""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT / "desk"), str(ROOT / "scripts"), str(ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

import companion_job as CJ                    # noqa: E402
import companion_when_ready as W              # noqa: E402
import companion_diagnostics as DG            # noqa: E402
import stream_util as U                       # noqa: E402
from desk.test_streams import Clock, DEC, IDS, START_MS, make_base, synthetic_fit     # noqa: E402

RANGE = (ROOT / ".github/workflows/range.yml").read_text()
STREAMS = (ROOT / ".github/workflows/research-streams.yml").read_text()


def steps(text):
    """[(name, block)] in file order."""
    out = []
    for blk in text.split("\n      - ")[1:]:
        name = next((x.split("name:", 1)[1].strip() for x in ("- " + blk).splitlines() if "name:" in x), blk.splitlines()[0])
        out.append((name, blk))
    return out


def index(prefix):
    return next(i for i, (n, _) in enumerate(steps(RANGE)) if n.startswith(prefix))


class Placement(unittest.TestCase):
    def test_the_primary_is_finished_before_any_passenger_starts(self):
        done = index("Persist the confirmation")
        order = [index(x) for x in ("Forecast (retrieve", "Publish the batch", "Confirm publication", "Persist the confirmation",
                                    "B1 companion", "RC1E successor", "Publish RC1E", "Confirm RC1E")]
        self.assertEqual(order, sorted(order))
        for n, blk in steps(RANGE)[:done + 1]:
            self.assertNotIn("range_rc1e", blk, n); self.assertNotIn("companion", blk.split("      #")[0], n)

    def test_no_passenger_can_fail_or_hold_the_run(self):
        for name in ("B1 companion", "RC1E successor", "Publish RC1E", "Confirm RC1E"):
            self.assertIn("continue-on-error: true", steps(RANGE)[index(name)][1], name)
        self.assertIn("timeout-minutes: 2", steps(RANGE)[index("B1 companion")][1])
        last = steps(RANGE)[-1][1]
        self.assertNotIn("steps.b1", last); self.assertNotIn("steps.rc1e", last)

    def test_the_writer_list_covers_what_the_range_job_now_pushes(self):
        allow = json.loads((ROOT / "scripts/writers.json").read_text())["writers"]["range"]["allow"]
        self.assertIn("streams/rc1d-b1/", allow); self.assertNotIn("streams/", allow)

    def test_both_jobs_go_through_the_same_wait(self):
        self.assertIn("python scripts/companion_when_ready.py", RANGE)
        self.assertIn("--stage companion-forecast --required --semantic -- python scripts/companion_when_ready.py", STREAMS)


class Primary:
    """A minute-hand for one range run: the steps of range.yml in file order with given durations (seconds)."""
    BASE = {"Desk offline tests": 100, "Forecast (retrieve": 4, "Publish the batch": 11, "Confirm publication": 2, "Persist the confirmation": 4,
            "B1 companion": 14, "RC1E successor": 29, "Publish RC1E": 9, "Confirm RC1E": 6}

    def __init__(self, text=RANGE, start=1000, **slow):
        self.t, self.at, d = start, {}, dict(self.BASE)
        for k, v in slow.items():
            d[{"b1": "B1 companion", "rc1e": "RC1E successor", "publish": "Publish the batch"}[k]] = v
        for name, _ in steps(text):
            k = next((x for x in d if name.startswith(x)), None)
            if k:
                self.at[k] = (self.t, self.t + d[k])
                self.t += d[k]
        prep = self.at["Forecast (retrieve"][1]
        self.window = (prep + 300 + 299) // 300 * 300                                    # first 5-minute mark at least 5 minutes on
        self.confirmed = self.at["Confirm publication"][1]

    @property
    def on_time(self):
        return self.confirmed < self.window


class SlowPassengers(unittest.TestCase):
    def test_a_slow_rc1e_no_longer_touches_the_primary(self):
        """RC1E's own limit is 300 s. In the 2.32.0 order that alone could carry RC1D past its window."""
        blocks = RANGE.split("\n      - ")
        k = [i for i, b in enumerate(blocks) if b.startswith("name: RC1E successor")][0]
        rc = blocks.pop(k)
        blocks.insert([i for i, b in enumerate(blocks) if b.startswith("name: Record preflight")][0], rc)
        old = "\n      - ".join(blocks)
        worst = range(1000, 1300)                                                        # every phase against the 5-minute marks
        self.assertTrue(any(not Primary(old, s, rc1e=300).on_time for s in worst))
        self.assertTrue(all(Primary(RANGE, s, rc1e=300).on_time for s in worst))

    def test_b1_is_in_time_at_every_phase_and_never_moves_the_primary(self):
        for s in range(1000, 1300):
            a, b = Primary(start=s), Primary(start=s, b1=120)
            self.assertEqual(a.confirmed, b.confirmed)
            self.assertGreaterEqual(a.window - a.at["B1 companion"][0], CJ.MIN_MARGIN_S)
            self.assertLess(a.at["B1 companion"][1], a.window)

    def test_the_recorded_history_would_have_been_in_time(self):
        out = DG.build(ROOT, "2026-12-22T00:00:00Z")
        self.assertEqual(out["replay"]["in_time"], out["replay"]["of"])
        self.assertGreaterEqual(out["primary_headroom_s"]["min"], CJ.MIN_MARGIN_S + DG.START_S)
        self.assertEqual({m: (v["registered"], v["attempted"]) for m, v in out["months"].items()},
                         {"2026-10": (165, 180), "2026-11": (21, 180), "2026-12": (11, 126)})
        self.assertEqual(out["late"]["n"], 233)
        self.assertLess(out["selection"]["standardized_difference_log_b0"], -1)          # the pairs are a quiet-regime sample


class Real(unittest.TestCase):
    """companion-1.3.0 itself on the 2026-09-30T20:00Z batch."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base = make_base(Path(self.tmp.name))
        f = CJ.fit_path(self.base, "2026-09"); f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(synthetic_fit()))

    def confirm(self, at):
        reg = CJ.registered(self.base)
        return CJ.confirm(self.base, clock=Clock(at), remote=lambda p: ("c0ffee", reg[Path(p).stem]["sha256"]))

    def test_frozen_right_after_the_primary_and_eligible(self):
        out = CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=18), clock=Clock(START_MS - 285_000), run={})
        self.assertEqual(len(out), 3)
        self.assertTrue(all(r["eligible"] for r in self.confirm(START_MS - 265_000)))

    def test_a_slow_fit_makes_it_late_and_late_stays_late(self):
        out = CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=18), clock=Clock(START_MS - 119_000), run={})
        self.assertEqual(out, [])
        self.assertEqual(CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=19), clock=Clock(START_MS - 600_000), run={}), [])
        self.assertFalse((self.base / CJ.REGISTRY).exists())

    def test_a_duplicate_dispatch_registers_nothing_twice(self):
        CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=18), clock=Clock(START_MS - 285_000), run={})
        self.assertEqual(CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=30), clock=Clock(START_MS - 200_000), run={}), [])
        self.assertEqual(len(U.rows(self.base / CJ.REGISTRY)), 3)

    def test_a_push_that_lands_after_the_window_is_not_eligible(self):
        CJ.forecast(self.base, now=DEC + dt.timedelta(minutes=18), clock=Clock(START_MS - 285_000), run={})
        self.assertFalse(any(r["eligible"] for r in self.confirm(START_MS + 1)))

    def test_looking_before_rc1d_exists_waits_instead_of_closing_the_opportunity(self):
        mf = self.base / "state/forecast_manifest.json"
        full = mf.read_text()
        mf.write_text(json.dumps({k: v for k, v in json.loads(full).items() if k != IDS[2]}))
        self.assertFalse(W.ready(self.base, DEC + dt.timedelta(minutes=10))[0])
        self.assertEqual(W.main([], self.base, DEC + dt.timedelta(minutes=10)), 0)
        self.assertFalse((self.base / CJ.ATTEMPTS).exists())                              # nothing was closed
        self.assertTrue(W.ready(self.base, DEC + dt.timedelta(minutes=61))[0])            # too late to wait: the job records the miss
        mf.write_text(full)
        self.assertTrue(W.ready(self.base, DEC + dt.timedelta(minutes=18))[0])


if __name__ == "__main__":
    unittest.main()
