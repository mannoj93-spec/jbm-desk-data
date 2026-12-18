"""PS1 lifecycle reconciliation (repo 2.31.0; Nov 29 2026 review C). The real November ledger is copied, the public
report path (desk/paper_ps1.report) is read before and after, and the frozen job modules are not edited."""
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "desk")]

import paper_ps1 as J  # noqa: E402
import ps1_lifecycle as L  # noqa: E402
import stream_util as U  # noqa: E402

KEY = J.PROTOCOL_SHA256
NOW = dt.datetime(2026, 11, 30, 13, 0, tzinfo=dt.timezone.utc)
RESUME_MS = 1793982245776            # 2026-11-06T16:24:05.776Z, the first verified fill after the Nov 1 job pause
LATE_PAUSE_MS = 1793971800000        # 2026-11-06T13:30:00Z, recorded after the resume


def copy_base():
    t = Path(tempfile.mkdtemp())
    (t / "streams").mkdir()
    shutil.copytree(ROOT / "streams/ps1", t / "streams/ps1")
    for d in ("desk", "state", "registry", "research", "data"):
        if (ROOT / d).exists():
            os.symlink(ROOT / d, t / d)
    (t / "reports").mkdir()                     # the report path writes here: never the checkout's own reports
    for f in (ROOT / "reports").glob("*.json"):
        if f.name != "paper_ps1.json":
            shutil.copy2(f, t / "reports" / f.name)
    return t


def money(r):
    """Everything in the report that depends on fills, returns and costs - not on the lifecycle label."""
    return {k: r.get(k) for k in ("arms", "paired", "outcomes", "execution_states", "integrity")}


class NovemberSequence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = U.lifecycle_rows(ROOT, "streams/ps1", KEY)
        if not any(r.get("t_ms") == RESUME_MS for r in rows) or not any(r.get("t_ms") == LATE_PAUSE_MS for r in rows):
            raise unittest.SkipTest("the November 2026 rows are not in this checkout's ledger")

    def setUp(self):
        self.base = copy_base()
        self.addCleanup(shutil.rmtree, self.base, True)
        self.ledger = self.base / "streams/ps1/lifecycle.jsonl"
        # The ledger as it stood before the reconciler ran in production (Nov 30 2026 16:28Z): the append-only file's
        # prefix up to its first reconciliation row. These tests are about that sequence, not today's file.
        lines = self.ledger.read_text().splitlines(keepends=True)
        cut = next((i for i, line in enumerate(lines) if '"reconciler"' in line), len(lines))
        self.ledger.write_text("".join(lines[:cut]))

    def test_production_appended_exactly_one_correction_row(self):
        rows = U.lifecycle_rows(ROOT, "streams/ps1", KEY)
        fixes = [r for r in rows if r.get("reconciler")]
        if not fixes:
            raise unittest.SkipTest("the reconciler has not run in this checkout's history")
        self.assertEqual(len(fixes), 1)
        self.assertEqual((fixes[0]["effective_ms"], fixes[0]["state"]), (RESUME_MS, "active"))

    def test_the_frozen_file_order_reads_paused_and_the_replay_reads_active(self):
        p = L.plan(self.base, KEY)
        self.assertEqual((p["file_order_state"], p["replayed_state"]), ("paused", "active"))
        self.assertEqual([o["effective_ms"] for o in p["out_of_order"]], [LATE_PAUSE_MS])
        c = p["correction"]
        self.assertEqual((c["effective_ms"], c["binds_pause"]["effective"], c["binds_resume"]["effective"]),
                         (RESUME_MS, "2026-11-01T21:30:00.000Z", "2026-11-06T16:24:05.776Z"))
        # the defect: the frozen job's own resume attempt writes nothing (same de-duplication key)
        before = self.ledger.read_bytes()
        U.transition(self.base, "streams/ps1", KEY, "active", by="job", reason="verified execution after a job pause",
                     t_ms=RESUME_MS)
        self.assertEqual(self.ledger.read_bytes(), before)
        self.assertEqual(U.lifecycle_state(self.base, "streams/ps1", KEY), "paused")

    def test_apply_fixes_state_and_label_with_identical_fills_returns_and_costs(self):
        r0 = J.report(base=self.base, now=NOW)
        self.assertEqual((r0["lifecycle"]["state"], r0["status"]), ("paused", "paused"))
        prior = self.ledger.read_bytes()
        out = L.apply(self.base, KEY, clock=lambda: 1796043600000)
        self.assertTrue(out["applied"])
        self.assertEqual(out["durable_state"], "active")
        self.assertTrue(self.ledger.read_bytes().startswith(prior))      # every prior row preserved byte for byte
        row = json.loads(self.ledger.read_text().splitlines()[-1])
        self.assertEqual((row["from"], row["state"], row["t_ms"], row["effective_ms"], row["recorded_ms"]),
                         ("paused", "active", 1796043600000, RESUME_MS, 1796043600000))
        r1 = J.report(base=self.base, now=NOW)
        self.assertEqual(r1["lifecycle"]["state"], "active")
        self.assertNotEqual(r1["status"], "paused")
        self.assertEqual(money(r0), money(r1))
        self.assertEqual(J.lifecycle(self.base)[0], "active")           # the frozen job's own reader agrees

    def test_retries_and_a_fresh_process_change_nothing(self):
        L.apply(self.base, KEY, clock=lambda: 1796043600000)
        once = self.ledger.read_bytes()
        self.assertFalse(L.apply(self.base, KEY, clock=lambda: 1796043700000)["applied"])
        out = subprocess.run([sys.executable, str(ROOT / "ps1_lifecycle.py"), "--apply", "--base", str(self.base)],
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(self.ledger.read_bytes(), once)
        self.assertEqual(L.plan(self.base, KEY)["finding"], "consistent")

    def test_the_frozen_job_does_not_re_pause_on_its_next_pass(self):
        L.apply(self.base, KEY, clock=lambda: 1796043600000)
        once = self.ledger.read_bytes()
        chain = J.verify_chain(self.base)
        J.reconcile(self.base, chain)                                    # the job's own bookkeeping pass
        self.assertEqual(self.ledger.read_bytes(), once)
        self.assertEqual(U.lifecycle_state(self.base, "streams/ps1", KEY), "active")


class Replay(unittest.TestCase):
    def rows(self, *spec):
        return [{"key": "k", "from": f, "state": s, "by": by, "reason": "r", "t_ms": t} for f, s, by, t in spec]

    def test_an_intervening_operator_pause_is_never_resumed_by_the_job(self):
        r = L.replay(self.rows(("approved", "active", "job", 1), ("active", "paused", "job", 10),
                               ("paused", "paused", "operator", 20), ("paused", "active", "job", 30)))
        self.assertEqual(r["state"], "paused")
        self.assertIn("refused", r["events"][-1]["note"])

    def test_operator_resume_ends_an_operator_pause_and_termination_is_final(self):
        r = L.replay(self.rows(("approved", "active", "job", 1), ("active", "paused", "operator", 10),
                               ("paused", "active", "operator", 20), ("active", "terminated", "operator", 30),
                               ("terminated", "active", "job", 40)))
        self.assertEqual(r["state"], "terminated")

    def test_the_november_shape_binds_the_resume_to_the_first_pause(self):
        r = L.replay(self.rows(("approved", "active", "job", 1), ("active", "paused", "job", 10),
                               ("paused", "active", "job", 30), ("active", "paused", "job", 20)))
        self.assertEqual(r["state"], "active")
        res = [e for e in r["events"] if e.get("resumes_pause")][0]
        self.assertEqual(res["resumes_pause"]["pos"], 1)
        self.assertEqual([o["pos"] for o in r["out_of_order"]], [3])

    def test_a_genuine_later_pause_stands(self):
        r = L.replay(self.rows(("approved", "active", "job", 1), ("active", "paused", "job", 10),
                               ("paused", "active", "job", 30), ("active", "paused", "job", 40)))
        self.assertEqual(r["state"], "paused")
        self.assertEqual(r["out_of_order"], [])

    def test_no_correction_is_proposed_for_an_operator_pause(self):
        with tempfile.TemporaryDirectory() as t:
            led = Path(t) / "streams/ps1/lifecycle.jsonl"
            led.parent.mkdir(parents=True)
            for row in self.rows(("proposed", "approved", "job", 0), ("approved", "active", "job", 1),
                                 ("active", "paused", "operator", 10), ("paused", "active", "job", 30),
                                 ("active", "paused", "job", 20)):
                with open(led, "a") as f:
                    f.write(json.dumps(row) + "\n")
            p = L.plan(Path(t), "k")
            self.assertIsNone(p["correction"])
            self.assertFalse(L.apply(Path(t), "k")["applied"])


if __name__ == "__main__":
    unittest.main()
