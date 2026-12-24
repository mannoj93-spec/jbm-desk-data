"""The spot order-book recorder (repo 2.35.0): what it stores, what it refuses to call data, its clock, and the branch it writes to.
Synthetic books and a real local git remote. Runs before every record."""
import io
import json
import math
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_tools import spot_book as B                 # noqa: E402

T = 1_798_146_000_000                                                             # 2026-12-24T21:00:00Z
MID = 50_000.0


def rows(side, n=600, step=2.5, size=0.1):
    """n levels, 0.5 bp apart, starting half a step from the mid."""
    sgn = -1 if side == "bid" else 1
    return [[MID + sgn * (step / 2 + i * step), size] for i in range(n)]


def answer(venue, now, bids=None, asks=None):
    s = lambda r: [[str(p), str(q)] for p, q in r]                                 # noqa: E731
    b, a = s(rows("bid") if bids is None else bids), s(rows("ask") if asks is None else asks)
    if venue == "okx":
        return {"code": "0", "msg": "", "data": [{"bids": b, "asks": a, "ts": str(now - 50)}]}
    if venue == "kraken":
        return {"error": [], "result": {"XXBTZUSD": {"bids": [x + [1] for x in b], "asks": [x + [1] for x in a]}}}
    if venue == "bitstamp":
        return {"timestamp": str(now // 1000), "microtimestamp": str(now * 1000 - 9), "bids": b, "asks": a}
    if venue == "coinbase":
        return {"bids": [x + [3] for x in b], "asks": [x + [3] for x in a], "sequence": 1, "time": B.E.iso(B.E.epoch_ms(now))}
    return {"lastUpdateId": 1, "bids": b, "asks": a}


class Exchanges:
    """All five, on one clock the test moves. fail[venue] is a list of answers to give before the good one."""

    def __init__(self, start, rtt=200, **fail):
        self.now, self.rtt, self.fail, self.log, self.lock = start, rtt, fail, [], threading.Lock()

    def clock(self):
        return self.now

    def sleep(self, s):
        with self.lock:
            self.now += int(s * 1000)

    def get(self, url, timeout):
        v = next(k for k, x in B.VENUES.items() if x["url"] == url)
        with self.lock:
            self.log.append((v, self.now))
            self.now += self.rtt
            r = self.fail[v].pop(0) if self.fail.get(v) else None
            now = self.now
        if isinstance(r, Exception):
            raise r
        if isinstance(r, tuple):
            return r
        return 200, json.dumps(answer(v, now) if r is None else r).encode()


def take(start=T - 180_000, **fail):
    x = Exchanges(start, **fail)
    return B.capture(T, x.get, x.clock, x.sleep), x


class Book(unittest.TestCase):
    def test_steps_reach_and_largest_level(self):
        a = rows("ask")
        a[10][1] = 7.5
        r = B.book(rows("bid"), a)
        self.assertEqual((r["mid"], r["best_bid"], r["best_ask"]), (MID, MID - 1.25, MID + 1.25))
        self.assertEqual((len(r["bid_steps_btc"]), len(r["ask_steps_btc"])), (25, 25))
        self.assertAlmostEqual(r["bid_steps_btc"][0], 2.0)                                 # 20 levels of 0.1 in the first 10 bp
        self.assertEqual(r["ask_largest"], [a[10][0], 7.5])
        self.assertAlmostEqual(r["bid_reach_bp"], 299.8, delta=0.1)

    def test_a_step_on_its_edge_belongs_inside(self):
        bids = [[MID - 5, 1.0]] + [[MID * (1 - k / 1e4), 1.0] for k in range(10, 40)]
        asks = [[MID + 5, 1.0]] + [[MID * (1 + k / 1e4), 1.0] for k in range(10, 40)]
        r = B.book(bids, asks)
        self.assertEqual((r["bid_steps_btc"][0], r["ask_steps_btc"][0]), (2.0, 2.0))

    def test_beyond_the_returned_book_is_unknown_not_zero(self):
        r = B.book(rows("bid", n=345), rows("ask"))                                        # bids end near 172 bp, as Kraken's did live
        self.assertEqual(r["bid_steps_btc"][16:19], [2.0, None, None])
        self.assertIsNotNone(r["ask_steps_btc"][24])
        rec = dict(r, state="ok")
        self.assertIsNotNone(B.band(rec, 170)); self.assertIsNone(B.band(rec, 180))
        holes = [x for x in rows("ask") if not MID * 1.005 < x[0] < MID * 1.007]
        self.assertEqual(B.book(rows("bid"), holes)["ask_steps_btc"][5], 0.0)              # inside its reach an empty step is a real zero

    def test_order_is_not_assumed_and_empty_levels_do_not_count(self):
        want = B.book(rows("bid"), rows("ask"))
        self.assertEqual(B.book(rows("bid")[::-1], rows("ask")[::-1]), want)
        self.assertEqual(B.book(rows("bid") + [[MID + 40, 0]], rows("ask") + [[MID * 9, 0]]), want)

    def test_impossible_books_are_refused(self):
        for bids, asks in ((rows("ask"), rows("bid")), (rows("bid", n=5), rows("ask")), ([], rows("ask")), (rows("bid"), []),
                           (rows("bid") + [[math.nan, 1]], rows("ask")), (rows("bid"), rows("ask") + [[60000, math.inf]]),
                           (rows("bid") + [[-1, 1]], rows("ask")), (rows("bid"), rows("ask") + [[60000, -2]])):
            with self.assertRaises(ValueError):
                B.book(bids, asks)

    def test_error_bodies_are_not_books(self):
        for v, js in (("okx", {"code": "50011", "msg": "Too Many Requests", "data": []}), ("kraken", {"error": ["EGeneral:Too many requests"]}),
                      ("kraken", {"error": [], "result": {"A": {}, "B": {}}}), ("binance", {"code": -1003, "msg": "Too much request weight"}),
                      ("coinbase", {"message": "NotFound"}), ("bitstamp", {"status": "error"})):
            with self.assertRaises(ValueError):
                B.sides(v, js)


class Capture(unittest.TestCase):
    def test_all_five_are_asked_a_minute_before_and_sealed(self):
        doc, x = take()
        self.assertEqual((doc["state"], doc["on_time"], set(doc["venues"])), ("complete", True, set(B.VENUES)))
        self.assertTrue(all(59_000 <= T - t <= 60_000 for _, t in x.log), x.log)
        self.assertTrue(B.verify(doc))
        self.assertFalse(B.verify(dict(doc, state="partial")))
        for v, r in doc["venues"].items():
            self.assertEqual((r["attempts"], len(r["sha256"])), (1, 64))
            self.assertEqual(r["t_event"] is None, v in ("binance", "kraken"))              # these two send no clock, and none is made up

    def test_a_late_start_is_recorded_as_late_or_missed(self):
        doc, _ = take(start=T + 30_000)
        self.assertEqual((doc["state"], doc["on_time"]), ("complete", False))
        doc, x = take(start=T + 241_000)
        self.assertEqual((doc["state"], doc["on_time"], doc["venues"], x.log), ("missed: started late", False, {}, []))

    def test_one_exchange_down_leaves_the_others(self):
        doc, x = take(okx=[OSError("reset"), (503, b"")], binance=[(429, b"slow")], kraken=[OSError("reset")])
        self.assertEqual({v: r["state"] for v, r in doc["venues"].items()},
                         {"binance": "rate-limited", "coinbase": "ok", "okx": "failed", "kraken": "ok", "bitstamp": "ok"})
        self.assertEqual(doc["state"], "partial: binance rate-limited, okx failed")
        n = [v for v, _ in x.log]
        self.assertEqual((n.count("binance"), n.count("okx"), n.count("kraken")), (1, 2, 2))
        self.assertEqual(doc["venues"]["okx"]["reason"], "HTTP 503")
        self.assertNotIn("bid_steps_btc", doc["venues"]["okx"])

    def test_nothing_answers(self):
        doc, _ = take(**{v: [(500, b""), (500, b"")] for v in B.VENUES})
        self.assertTrue(doc["state"].startswith("failed: ")); self.assertFalse(doc["on_time"])

    def test_an_old_book_is_stale(self):
        old = answer("okx", T - 600_000)
        doc, _ = take(okx=[old])
        self.assertEqual((doc["venues"]["okx"]["state"], B.band(doc["venues"]["okx"], 100)), ("stale", None))


class Reading(unittest.TestCase):
    def test_a_pooled_figure_needs_every_exchange(self):
        doc, _ = take()
        p = B.pooled(doc, 100)
        self.assertEqual((p["bid"], p["ask"], p["imbalance"], p["missing"]), (100.0, 100.0, 0.0, []))
        doc, _ = take(kraken=[(429, b"")])
        self.assertEqual(B.pooled(doc, 100), {"bid": None, "ask": None, "imbalance": None, "missing": ["kraken"]})
        self.assertEqual(B.pooled(doc, 100, ("binance", "coinbase"))["bid"], 40.0)

    def test_sign_of_the_imbalance(self):
        doc, _ = take(binance=[answer("binance", T, asks=rows("ask", size=0.4))])
        self.assertLess(B.pooled(doc, 100)["imbalance"], 0)                               # asks stacked: negative

    def test_bands_are_whole_steps(self):
        doc, _ = take()
        for bp in (0, 25, 260):
            with self.assertRaises(ValueError):
                B.band(doc["venues"]["okx"], bp)

    def test_coverage_counts_gaps_and_broken_files(self):
        with tempfile.TemporaryDirectory() as d:
            doc, _ = take()
            for k in (0, 1, 3):                                                             # the third slot is missing
                x = Exchanges(T + k * B.QUARTER - 90_000)
                one = B.capture(T + k * B.QUARTER, x.get, x.clock, x.sleep)
                f = Path(d) / B.slot_path(T + k * B.QUARTER)
                f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(B.raw_of(one))
            f.write_text(f.read_text().replace('"complete"', '"complete!"'))
            c = B.coverage(d)
        self.assertEqual((c["slots_due"], c["slots"], c["complete"], len(c["broken"])), (2, 2, 2, 1))
        self.assertEqual(c["venues"]["okx"], {"ok": 2, "reach_50bp": 2, "reach_100bp": 2, "reach_200bp": 2, "reach_250bp": 2})


class Branch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.d = Path(self.tmp.name)
        self.url = str(self.d / "remote")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", self.url], check=True)
        subprocess.run(["git", "-C", self.url, "config", "uploadpack.allowFilter", "true"], check=True)

    def open(self, n):
        return B.DataBranch("file://" + self.url, self.d / n).open()

    def remote(self, *a):
        return subprocess.run(["git", "-C", self.url, *a], check=True, capture_output=True, text=True).stdout

    def test_slots_accumulate_across_runs(self):
        for k in range(3):
            r = self.open(f"w{k}").publish(f"books/{k}.json", f"{k}\n".encode(), f"slot {k}")
            self.assertEqual((r["state"], r["tries"]), ("durable", 1))
        self.assertEqual(self.remote("ls-tree", "-r", "--name-only", B.BRANCH).split(), ["books/0.json", "books/1.json", "books/2.json"])
        self.assertEqual(self.remote("show", f"{B.BRANCH}:books/1.json"), "1\n")
        self.assertEqual(self.remote("rev-list", "--count", B.BRANCH).strip(), "3")
        self.assertEqual(self.remote("for-each-ref", "--format=%(refname)").split(), [f"refs/heads/{B.BRANCH}"])    # and nothing else

    def test_two_runs_at_once_both_land(self):
        a, b = self.open("a"), self.open("b")
        self.assertEqual(a.publish("books/a.json", b"a\n", "a")["state"], "durable")
        r = b.publish("books/b.json", b"b\n", "b")
        self.assertEqual((r["state"], r["tries"]), ("durable", 2))
        self.assertEqual(self.remote("ls-tree", "-r", "--name-only", B.BRANCH).split(), ["books/a.json", "books/b.json"])

    def test_a_slot_is_never_overwritten(self):
        self.open("a").publish("books/a.json", b"first\n", "a")
        r = self.open("b").publish("books/a.json", b"second\n", "again")
        self.assertTrue(r["state"].startswith("refused")); self.assertIsNone(r["durable_ms"])
        self.assertEqual(self.remote("show", f"{B.BRANCH}:books/a.json"), "first\n")
        self.assertEqual(self.open("c").publish("books/a.json", b"first\n", "same bytes")["state"], "durable")
        self.assertEqual(self.remote("rev-list", "--count", B.BRANCH).strip(), "1")

    def test_a_silent_remote_is_not_an_empty_branch(self):
        with self.assertRaises(RuntimeError):
            B.DataBranch("file://" + str(self.d / "gone"), self.d / "x").open()

    def test_a_push_that_never_lands_is_not_durable(self):
        br = self.open("a")
        hook = Path(self.url) / "hooks/pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n"); hook.chmod(0o755)
        r = br.publish("books/a.json", b"a\n", "a", attempts=2)
        self.assertEqual((r["state"], r["durable_ms"], r["tries"]), ("not confirmed", None, 2))

    def test_never_main(self):
        for n in ("main", "master"):
            with self.assertRaises(ValueError):
                B.DataBranch(self.url, self.d / n, n)

    def test_a_whole_run_and_its_repeat(self):
        x = Exchanges(T - 170_000)
        real = B.capture
        with mock.patch.object(B, "capture", lambda s, run=None: real(s, x.get, x.clock, x.sleep, run)), mock.patch("builtins.print"):
            self.assertEqual(B.run(T, "file://" + self.url), 0)
            asked = len(x.log)
            self.assertEqual(B.run(T, "file://" + self.url), 0)
        self.assertEqual(len(x.log), asked)                                                 # the repeat asked no exchange
        doc = json.loads(self.remote("show", f"{B.BRANCH}:{B.slot_path(T)}"))
        self.assertTrue(B.verify(doc)); self.assertEqual(doc["slot_utc"], "2026-12-24T21:00:00Z")


class Dispatch(unittest.TestCase):
    ENV = {"GITHUB_TOKEN": "t", "GITHUB_REPOSITORY": "o/r"}

    def go(self, now, titles=(), **env):
        sent = []

        def opener(req, timeout):
            sent.append((req.get_method(), req.full_url, req.data))
            r = io.BytesIO(json.dumps({"workflow_runs": [{"display_title": t} for t in titles]}).encode())
            r.status = 204
            return r
        with mock.patch.dict(os.environ, {**self.ENV, **env}), mock.patch("builtins.print"):
            self.assertEqual(B.dispatch(opener, now), 0)
        return sent

    def test_the_next_quarter_hour_once(self):
        s = self.go(T - 170_000)
        self.assertEqual([m for m, *_ in s], ["GET", "POST"])
        self.assertTrue(s[1][1].endswith("/actions/workflows/spot-book.yml/dispatches"))
        self.assertEqual(json.loads(s[1][2]), {"ref": "main", "inputs": {"slot": "2026-12-24T21:00:00Z"}})
        self.assertEqual(json.loads(self.go(T)[1][2])["inputs"]["slot"], "2026-12-24T21:15:00Z")
        self.assertEqual([m for m, *_ in self.go(T - 170_000, titles=["Spot books 2026-12-24T21:00:00Z"])], ["GET"])

    def test_off_means_off(self):
        self.assertEqual(self.go(T - 170_000, SPOT_BOOK="off"), [])
        self.assertEqual(len(self.go(T - 170_000, SPOT_BOOK="")), 2)

    def test_the_workflow_carries_the_slot_in_its_title_and_cannot_block_a_writer(self):
        y = (ROOT / ".github/workflows/spot-book.yml").read_text()
        self.assertIn("run-name: Spot books ${{ inputs.slot", y)
        self.assertNotIn("group: repo-write", y)
        r = ROOT / ".github/workflows/recovery.yml"
        step = r.read_text().split("Start the next spot order-book record")[1].split("service-watch:")[0]
        self.assertIn("continue-on-error: true", step); self.assertIn("vars.SPOT_BOOK", step)


if __name__ == "__main__":
    unittest.main()
