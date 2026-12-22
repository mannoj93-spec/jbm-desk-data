"""DIR1's isolated shadow capture (repo 2.34.0): order, budgets, honesty about availability, and the branch it writes to.
Synthetic market data; the frozen panel, the guarded runner and a real local git remote. Runs before every shadow capture."""
import datetime as dt
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_tools import dir1_capture as C              # noqa: E402
from research_tools import panel as P                     # noqa: E402

T = int(dt.datetime(2026, 12, 18, 15, tzinfo=dt.timezone.utc).timestamp() * 1000)
MIN = 60_000
PROTO = json.loads(C.PROTOCOL.read_text())


class Exchange:
    """Binance as the capture sees it, on a clock the test moves. Prices drift up; the book is stamped with its own time."""

    def __init__(self, start, rtt=200, oi_lag=300_000):
        self.now, self.rtt, self.oi_lag, self.log, self.fail = start, rtt, oi_lag, [], {}

    def clock(self):
        return self.now

    def sleep(self, s):
        self.now += int(s * 1000)

    def get(self, path, timeout):
        k = next(n for n, u in C.SOURCES.items() if u == path)
        self.log.append((k, (T - self.now) / 1000))
        self.now += self.rtt
        todo = self.fail.get(k)
        if todo:
            r = todo.pop(0)
            if isinstance(r, Exception):
                raise r
            if r is not None:
                return r
        t = self.now
        if k == "depth":
            js = {"E": t - 20, "bids": [[str(45000 - i), "2"] for i in range(1, 300)], "asks": [[str(45000 + i), "2"] for i in range(1, 300)]}
        elif k == "bars":
            o = t // MIN * MIN
            js = [[o - i * MIN, "45000", "45010", "44990", str(45000 + (100 - i) / 10), "10", 0, "450000", 5, "6", "270000"] for i in range(99, -1, -1)]
        else:
            last = (t - self.oi_lag) // (5 * MIN) * 5 * MIN
            js = [{"timestamp": last - i * 5 * MIN, "sumOpenInterest": str(117000 + (20 - i)), "sumOpenInterestValue": "5e9"} for i in range(19, -1, -1)]
        return 200, json.dumps(js).encode()


def take(start=T - 10 * MIN, **fail):
    x = Exchange(start)
    x.fail = fail
    return C.capture(T, x.get, x.clock, x.sleep), x


class Capture(unittest.TestCase):
    def test_order_and_moments(self):
        doc, x = take()
        self.assertEqual(doc["state"], "captured"); self.assertTrue(C.verify(doc))
        self.assertEqual([k for k, _ in x.log], ["depth", "bars", "oi"])
        self.assertAlmostEqual(x.log[0][1], 150, delta=1); self.assertAlmostEqual(x.log[1][1], 117, delta=1)
        self.assertGreater(T - doc["observed_at"], 60_000)                                 # over a minute left to publish
        bars = doc["parts"]["bars"]["body"]
        self.assertEqual(bars[-1][0] + MIN, T - C.FLOW_END_S * 1000)                        # the forming minute was dropped
        m = doc["parts"]["depth"]["body"]["t_event"]
        self.assertTrue(T - (C.FLOW_END_S + 900) * 1000 <= m <= T - C.FLOW_END_S * 1000)    # the book lies inside the flow window

    def test_a_late_start_captures_nothing(self):
        doc, x = take(start=T - 154_000)
        self.assertEqual((doc["state"], doc["parts"], x.log), ("missed: started late", {}, []))
        row, _ = C.CapturePanelSource(doc, None).row_at(T)
        self.assertFalse(C.judge(row, PROTO)["eligible"])

    def test_retries_are_bounded_and_a_rate_limit_is_final(self):
        doc, x = take(depth=[OSError("reset"), None])
        self.assertEqual((doc["state"], doc["parts"]["depth"]["attempts"]), ("captured", 2))
        doc, x = take(bars=[(429, b"slow down")])
        self.assertEqual((doc["parts"]["bars"]["state"], [k for k, _ in x.log].count("bars")), ("rate-limited", 1))
        self.assertEqual(doc["parts"]["oi"]["state"], "ok")                                # the others are kept
        doc, x = take(oi=[(500, b""), (500, b""), None])
        self.assertEqual((doc["state"], doc["parts"]["oi"]["reason"]), ("partial: oi failed", "HTTP 500"))
        self.assertFalse(C.judge(C.CapturePanelSource(doc, doc["observed_at"]).row_at(T)[0], PROTO)["eligible"])

    def test_malformed_answers_are_not_data(self):
        good = [[(k - 100) * MIN, "1", "2", "0.5", "1.5", "3", 0, "4", 5, "1", "1"] for k in range(100)]
        for name, js in (("bars", good[:50] + good[51:]), ("bars", good[:5]), ("bars", [g[:2] + ["0.1"] + g[3:] for g in good]),
                         ("depth", {"E": 1, "bids": [], "asks": [["1", "1"]]}), ("depth", {"bids": [["1", "1"]], "asks": [["2", "1"]]}),
                         ("oi", []), ("oi", [{"timestamp": 9 * MIN, "sumOpenInterest": "1", "sumOpenInterestValue": "1"}]),
                         ("oi", {"code": -1121, "msg": "Invalid symbol."})):
            with self.assertRaises((ValueError, KeyError)):
                C.parse(name, js, 0)


class FrozenPanel(unittest.TestCase):
    def test_the_frozen_panel_accepts_a_capture_within_the_unchanged_limit(self):
        self.assertEqual((P.VERSION, PROTO["status"], PROTO["inputs"]["max_input_age_s"]), ("panel-1.1.0", "prepared", 900))
        doc, _ = take()
        v = C.judge(C.CapturePanelSource(doc, T - 40_000).row_at(T)[0], PROTO)
        self.assertTrue(v["eligible"], v); self.assertLessEqual(max(v["ages_s"].values()), 900)

    def test_nothing_after_the_decision_is_used(self):
        doc, _ = take()
        for at in (T + 1, None):                                                          # durable a millisecond late, or never
            v = C.judge(C.CapturePanelSource(doc, at).row_at(T)[0], PROTO)
            self.assertFalse(v["eligible"]); self.assertTrue(all("missing" in r for r in v["reasons"]), v["reasons"])

    def test_the_captured_book_wins_over_the_collectors_older_one(self):
        """The rule takes the snapshot nearest the flow window. The collector's, 14 minutes back, also lies inside it."""
        doc, _ = take()
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "data/snap").mkdir(parents=True)
            old = {"t": T - 16 * MIN, "observed_at": T - 16 * MIN + 500, "depth_binance_usdt": {"st": "ok", "t_event": T - 16 * MIN, "bid_btc_25": 1000.0, "ask_btc_25": 1000.0}}
            (Path(d) / "data/snap/2026-12.jsonl").write_text(json.dumps(old) + "\n")
            row = P.build(C.CaptureStore(d, doc, T - 40_000, T), T, T + 1)["rows"][0]
        self.assertEqual(row["inputs"]["sources"]["depth"]["age_s"], (T - doc["parts"]["depth"]["body"]["t_event"]) // 1000)

    def test_the_baseline_arm_runs_through_the_guarded_runner(self):
        doc, _ = take()
        sent = []
        with mock.patch.object(C.time, "sleep"):
            r = C.slot(T, doc, T - 40_000, "test", PROTO, publish=lambda rec: sent.append(rec) or {"durable_ms": T + 30_000, "state": "durable"}, clock=lambda: T + 1000)
        self.assertTrue(r["eligible"]); self.assertEqual(r["baseline"]["runner_state"], "published")
        self.assertTrue(0 <= r["baseline"]["p_up"] <= 1); self.assertTrue(r["baseline"]["on_time"]); self.assertTrue(sent[0]["shadow"])
        self.assertIn("no trained artifact", r["statistical"])                             # never filled in
        late = C.slot(T, doc, T - 40_000, "test", PROTO, publish=lambda rec: {"durable_ms": T + 601_000}, clock=lambda: T + 1000)
        self.assertFalse(late["baseline"]["on_time"])
        lost = C.slot(T, doc, None, "test", PROTO)
        self.assertEqual((lost["eligible"], lost["baseline"]), (False, None))


class ShadowBranch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.d = Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.d / "remote")], check=True)
        self.url = str(self.d / "remote")

    def open(self, n):
        return C.Branch(self.url, self.d / n).open()

    def test_durable_means_read_back(self):
        a = self.open("a")
        r = a.publish({"captures/x.json": b"1\n"}, "one")
        self.assertEqual((r["state"], r["tries"]), ("durable", 1)); self.assertIsNotNone(r["durable_ms"])
        self.assertEqual(subprocess.run(["git", "-C", self.url, "show", f"{C.BRANCH}:captures/x.json"], capture_output=True).stdout, b"1\n")
        self.assertEqual(subprocess.run(["git", "-C", self.url, "rev-parse", "-q", "--verify", "main"], capture_output=True).returncode, 1)

    def test_two_writers_and_a_repeat(self):
        a, b = self.open("a"), None
        a.publish({"captures/x.json": b"1\n"}, "one")
        b = self.open("b")
        self.assertEqual(a.publish({"captures/y.json": b"2\n"}, "two")["state"], "durable")
        r = b.publish({"captures/z.json": b"3\n"}, "three")                              # b is behind: rejected once, then on top
        self.assertEqual((r["state"], r["tries"]), ("durable", 2))
        self.assertEqual(b.publish({"captures/z.json": b"3\n"}, "again")["state"], "durable")     # the same bytes: nothing new
        self.assertTrue(b.publish({"captures/x.json": b"other\n"}, "rewrite")["state"].startswith("refused"))
        c = self.open("c")
        self.assertTrue(all(c.has(f"captures/{k}.json") for k in "xyz"))

    def test_an_unreachable_remote_is_not_durable(self):
        a = self.open("a"); a.publish({"captures/x.json": b"1\n"}, "one")
        os.rename(self.url, self.url + ".gone")
        r = a.publish({"captures/y.json": b"2\n"}, "two")
        self.assertEqual((r["state"], r["durable_ms"]), ("not confirmed", None))

    def test_never_main(self):
        with self.assertRaises(ValueError):
            C.Branch(self.url, self.d / "m", name="main")

    def test_a_decision_is_captured_once(self):
        doc, x = take()
        with mock.patch.object(C, "capture", lambda d, run=None: C._seal(dict(doc, run=run), x.clock)), \
                mock.patch.object(C.time, "sleep"), mock.patch.object(C, "now_ms", lambda: T - 40_000), mock.patch("sys.stdout", io.StringIO()) as out:
            C.run(T, self.url); first = out.getvalue()
            self.assertEqual(C.run(T, self.url), 0)
        self.assertIn("already recorded", out.getvalue()[len(first):])


class Dispatch(unittest.TestCase):
    def go(self, minute, var="on", titles=()):
        calls = []

        class R(io.BytesIO):
            status = 204

        def opener(req, timeout=0):
            calls.append((req.get_method(), json.loads(req.data)["inputs"] if req.data else None))
            return R(json.dumps({"workflow_runs": [{"display_title": t} for t in titles]}).encode())
        env = {"DIR1_SHADOW": var, "GITHUB_TOKEN": "t", "GITHUB_REPOSITORY": "o/r"}
        with mock.patch.dict(os.environ, env), mock.patch("sys.stdout", io.StringIO()):
            C.dispatch(opener, T - 60 * MIN + minute * MIN)
        return calls

    def test_off_by_default_and_once_an_hour(self):
        self.assertEqual(self.go(42, var=""), []); self.assertEqual(self.go(42, var="live"), [])
        self.assertEqual(self.go(12), []); self.assertEqual(self.go(57), [])
        self.assertEqual(self.go(42)[-1], ("POST", {"decision": "2026-12-18T15:00:00Z"}))
        self.assertEqual([m for m, _ in self.go(42, titles=["DIR1 shadow 2026-12-18T15:00:00Z"])], ["GET"])

    def test_the_workflow_touches_neither_main_nor_the_write_lock(self):
        wf = (ROOT / ".github/workflows/dir1-shadow.yml")
        if not wf.is_file():
            self.skipTest("workflows are not in this sparse checkout")
        text = wf.read_text()
        self.assertNotIn("repo-write\n", text.replace("no repo-write lock", "")); self.assertNotIn("commit_push.sh", text)
        self.assertNotIn("schedule:", text); self.assertIn("group: dir1-shadow", text)


if __name__ == "__main__":
    unittest.main()
