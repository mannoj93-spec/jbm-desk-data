"""spot_book - the displayed BTC spot order book of five exchanges, every quarter hour (spot-book-1.0.0, repo 2.35.0).
A RECORDER ONLY: it computes no signal, registers and scores nothing, and no study, report or forecast reads it.

Why. Whether a lopsided spot book says anything about the next move cannot be tested on history: no public archive of spot
depth exists. (The futures book has one; on it no effect was demonstrated - docs/proposals/2026-12-24-spot-book-imbalance.md.)
So the record has to be made forward, and every quarter hour not recorded is lost to the test.

What is stored, per exchange. The displayed size in BTC in 10-basis-point steps of distance from that exchange's own mid price, out
to 2.5% on each side; how far the returned book reached; the largest single price level on each side; the exchange's own clock where it
gives one, and ours. The raw answer is not kept (Coinbase alone is megabytes), only its SHA-256. A step the returned book does not
reach is null - unknown, never zero: Binance and OKX cap their answer near 5,000 levels, which can end before 2.5%.
Orders on a book are offers that can be withdrawn. Nothing here is a trade.

When. The five books are asked for together 60 seconds before the quarter hour, so a decision at the quarter hour could have had them.
A run that starts late still records, up to four minutes past it, and is marked `on_time: false`; later than that it records the miss.

Safety. Two attempts per exchange inside a fixed budget; a 418 or 429 ends that exchange for the slot; a failed exchange leaves the
others stored with their own states; a slot is written once and never overwritten. It pushes only to the branch `spot-book-data`,
never to main: no checkout, lock, writer or report of production sees it.

    python -m research_tools.spot_book run [--slot ISO]        wait, capture, publish to the data branch
    python -m research_tools.spot_book rehearse --out DIR      capture now and write locally; no push
    python -m research_tools.spot_book dispatch                from the recovery dispatcher: start the next slot's run once
    python -m research_tools.spot_book coverage --dir DIR      what a checkout of the data branch holds
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_tools import evidence_contract as E         # noqa: E402

VERSION = "spot-book-1.0.0"
SCHEMA = "spot-book/1"
BRANCH = "spot-book-data"
QUARTER = 900_000
STEP_BP, STEPS = 10, 25                                                          # 25 steps of 10 bp: out to 2.5%
PLAN = {"at_s_before": 60, "latest_s_after": 240, "budget_s": 40, "timeout_s": 18, "attempts": 2, "max_event_age_s": 60, "min_levels": 20}
VENUES = {
    "binance": {"pair": "BTC-USDT", "url": "https://data-api.binance.vision/api/v3/depth?symbol=BTCUSDT&limit=5000"},
    "coinbase": {"pair": "BTC-USD", "url": "https://api.exchange.coinbase.com/products/BTC-USD/book?level=2"},
    "okx": {"pair": "BTC-USDT", "url": "https://www.okx.com/api/v5/market/books-full?instId=BTC-USDT&sz=5000"},
    "kraken": {"pair": "BTC-USD", "url": "https://api.kraken.com/0/public/Depth?pair=XBTUSD&count=500"},
    "bitstamp": {"pair": "BTC-USD", "url": "https://www.bitstamp.net/api/v2/order_book/btcusd/"},
}


def now_ms():
    return int(time.time() * 1000)


def http(url, timeout):
    """(status, body bytes). Raises on transport failure."""
    req = urllib.request.Request(url, headers={"User-Agent": "jbm-desk spot-book", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()[:300]


# ------------------------------------------------------------------------------------------------------ one exchange
def sides(venue, js):
    """(bids, asks, exchange time in ms or None) from the exchange's own answer. An error body raises."""
    if venue == "okx":
        if str(js.get("code")) != "0":
            raise ValueError(f"error body {js.get('code')}")
        js = js["data"][0]
        return js["bids"], js["asks"], int(js["ts"])
    if venue == "kraken":
        if js.get("error"):
            raise ValueError(f"error body {js['error'][0]}")
        books = list(js["result"].values())
        if len(books) != 1:
            raise ValueError(f"{len(books)} books in one answer")
        return books[0]["bids"], books[0]["asks"], None
    if "bids" not in js or "asks" not in js:
        raise ValueError(f"error body {str(js.get('msg') or js.get('message') or js.get('code'))[:60]}")
    ts = None
    if venue == "bitstamp":
        ts = int(js["microtimestamp"]) // 1000
    if venue == "coinbase" and js.get("time"):
        ts = int(E.instant(js["time"]).timestamp() * 1000)
    return js["bids"], js["asks"], ts


def book(bids, asks) -> dict:
    """The stored shape. Prices and sizes must be positive and finite and the book uncrossed; order is not assumed."""
    out, sided = {}, {}
    for name, rows in (("bid", bids), ("ask", asks)):
        lv = [(float(r[0]), float(r[1])) for r in rows]
        if any(not (math.isfinite(p) and math.isfinite(q)) or p <= 0 or q < 0 for p, q in lv):
            raise ValueError(f"an impossible {name} level")
        lv = [(p, q) for p, q in lv if q > 0]
        if len(lv) < PLAN["min_levels"]:
            raise ValueError(f"only {len(lv)} {name} levels")
        sided[name] = lv
    bb, ba = max(p for p, _ in sided["bid"]), min(p for p, _ in sided["ask"])
    if bb >= ba:
        raise ValueError("a crossed book")
    mid = (bb + ba) / 2
    out.update(mid=round(mid, 4), best_bid=bb, best_ask=ba)
    for name, lv in sided.items():
        dist = [(abs(p - mid) / mid * 1e4, p, q) for p, q in lv]
        reach = max(d for d, _, _ in dist)
        steps = [0.0] * STEPS
        for d, _, q in dist:
            i = max(0, math.ceil(d / STEP_BP - 1e-9) - 1)
            if i < STEPS:
                steps[i] += q
        near = [(q, p) for d, p, q in dist if d <= STEP_BP * STEPS]
        out[f"{name}_steps_btc"] = [round(s, 5) if (i + 1) * STEP_BP <= reach + 1e-9 else None for i, s in enumerate(steps)]
        out[f"{name}_reach_bp"] = round(min(reach, 10_000.0), 1)
        out[f"{name}_levels"] = len(lv)
        out[f"{name}_largest"] = [max(near)[1], round(max(near)[0], 5)] if near else None
    return out


def fetch(venue, stop_ms, get=http, clock=now_ms, sleep=time.sleep) -> dict:
    """One exchange within the budget: {state: ok | stale | rate-limited | failed, ...}. Every failure is recorded with its reason."""
    tries, why = 0, "no time left"
    base = {"pair": VENUES[venue]["pair"]}
    while tries < PLAN["attempts"] and clock() < stop_ms:
        tries += 1
        sent = clock()
        try:
            code, raw = get(VENUES[venue]["url"], max(1.0, min(float(PLAN["timeout_s"]), (stop_ms - sent) / 1000)))
        except Exception as exc:                                                 # noqa: BLE001 - recorded, never hidden
            why = type(exc).__name__
            sleep(1)
            continue
        got = clock()
        if code in (418, 429):
            return dict(base, state="rate-limited", reason=f"HTTP {code}", attempts=tries, t_sent=sent, t_ret=got)
        if code != 200:
            why = f"HTTP {code}"
            sleep(1)
            continue
        try:
            bids, asks, ts = sides(venue, json.loads(raw))
            body = book(bids, asks)
        except (ValueError, TypeError, KeyError, IndexError, AttributeError) as exc:
            why = f"malformed: {type(exc).__name__}: {str(exc)[:80]}"
            sleep(1)
            continue
        old = ts is not None and got - ts > PLAN["max_event_age_s"] * 1000
        return dict(base, state="stale" if old else "ok", attempts=tries, t_sent=sent, t_ret=got, t_event=ts,
                    sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), **body)
    return dict(base, state="failed", reason=why, attempts=tries, t_sent=None, t_ret=None)


# ----------------------------------------------------------------------------------------------------------- one slot
def _seal(doc, clock):
    doc["observed_at"] = clock()
    doc["sha256"] = E.content_sha256({k: v for k, v in doc.items() if k != "sha256"})
    return doc


def verify(doc) -> bool:
    return isinstance(doc, dict) and doc.get("schema") == SCHEMA and doc.get("sha256") == E.content_sha256({k: v for k, v in doc.items() if k != "sha256"})


def capture(slot_ms, get=http, clock=now_ms, sleep=time.sleep, run=None) -> dict:
    """Wait for the moment, ask all five together. `on_time` means every stored book had returned by the quarter hour."""
    doc = {"schema": SCHEMA, "version": VERSION, "slot_utc": E.iso(E.epoch_ms(slot_ms)), "slot_ms": slot_ms, "plan": PLAN, "step_bp": STEP_BP,
           "run": run or {}, "started_ms": clock(), "venues": {}}
    if doc["started_ms"] > slot_ms + PLAN["latest_s_after"] * 1000:
        doc.update(state="missed: started late", on_time=False)
        return _seal(doc, clock)
    wait = (slot_ms - PLAN["at_s_before"] * 1000 - clock()) / 1000
    if wait > 0:
        sleep(wait)
    stop = clock() + PLAN["budget_s"] * 1000
    with ThreadPoolExecutor(len(VENUES)) as ex:
        jobs = {v: ex.submit(fetch, v, stop, get, clock, sleep) for v in VENUES}
        doc["venues"] = {v: j.result() for v, j in jobs.items()}
    good = [v for v, r in doc["venues"].items() if r["state"] == "ok"]
    bad = [f"{v} {r['state']}" for v, r in doc["venues"].items() if r["state"] != "ok"]
    doc["state"] = "complete" if not bad else ("partial: " if good else "failed: ") + ", ".join(bad)
    doc["on_time"] = bool(good) and all(doc["venues"][v]["t_ret"] <= slot_ms for v in good)
    return _seal(doc, clock)


# ------------------------------------------------------------------------------------------------------------- reading
def band(rec, bp):
    """(bid BTC, ask BTC) within `bp` of the exchange's mid, or None when the book did not reach that far on both sides."""
    if bp % STEP_BP or not 0 < bp <= STEP_BP * STEPS:
        raise ValueError(f"a band is a multiple of {STEP_BP} bp up to {STEP_BP * STEPS}")
    if rec.get("state") != "ok":
        return None
    n = bp // STEP_BP
    b, a = rec["bid_steps_btc"][:n], rec["ask_steps_btc"][:n]
    return None if None in b or None in a else (sum(b), sum(a))


def pooled(doc, bp, venues=tuple(VENUES)):
    """{bid, ask, imbalance, missing} over a FIXED set of exchanges. A missing exchange gives no figure: a total over whichever
    exchanges answered would move with their availability, not with the book."""
    got = {v: band(doc["venues"].get(v, {}), bp) for v in venues}
    missing = [v for v, x in got.items() if x is None]
    if missing:
        return {"bid": None, "ask": None, "imbalance": None, "missing": missing}
    b, a = sum(x[0] for x in got.values()), sum(x[1] for x in got.values())
    return {"bid": round(b, 3), "ask": round(a, 3), "imbalance": round((b - a) / (b + a), 5) if b + a else None, "missing": []}


def coverage(root) -> dict:
    """What a checkout of the data branch holds, counted from the files, with every hash checked."""
    docs, broken = [], []
    for f in sorted(Path(root).glob("books/*/*/*.json")):
        try:
            d = json.loads(f.read_text())
            (docs if verify(d) else broken).append(d if verify(d) else str(f))
        except ValueError:
            broken.append(str(f))
    if not docs:
        return {"slots": 0, "broken": broken}
    first, last = docs[0]["slot_ms"], docs[-1]["slot_ms"]
    due = (last - first) // QUARTER + 1
    out = {"first": docs[0]["slot_utc"], "last": docs[-1]["slot_utc"], "slots_due": due, "slots": len(docs), "broken": broken,
           "complete": sum(d["state"] == "complete" for d in docs), "on_time": sum(bool(d["on_time"]) for d in docs), "venues": {}}
    for v in VENUES:
        recs = [d["venues"].get(v, {}) for d in docs]
        out["venues"][v] = {"ok": sum(r.get("state") == "ok" for r in recs), **{f"reach_{bp}bp": sum(band(r, bp) is not None for r in recs) for bp in (50, 100, 200, 250)}}
    return out


# ----------------------------------------------------------------------------------------------------- the data branch
class DataBranch:
    """Adds one file per slot to a branch without checking the branch out: trees are fetched, stored books are not, so a run costs the
    same after a year. Never force-pushes, never overwrites a slot, never touches main."""

    def __init__(self, url, work, name=BRANCH, clock=now_ms):
        if name in ("main", "master"):
            raise ValueError("the data branch is never main")
        self.url, self.dir, self.name, self.clock, self.tip = url, Path(work), name, clock, None

    def git(self, *a, check=True, data=None, timeout=60):
        env = dict(os.environ, GIT_INDEX_FILE=str(self.dir / "slot.index"), GIT_TERMINAL_PROMPT="0")
        r = subprocess.run(["git", "-C", str(self.dir), *a], capture_output=True, input=data, timeout=timeout, env=env)
        if check and r.returncode:
            raise RuntimeError(f"git {a[0]}: {r.stderr.decode(errors='replace').strip()[-200:]}")
        return r

    def out(self, *a, **k):
        return self.git(*a, **k).stdout.decode().strip()

    def open(self):
        self.dir.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q")
        self.git("remote", "add", "origin", self.url)
        for k, v in (("user.name", "spot-book"), ("user.email", "spot-book@users.noreply.github.com"), ("commit.gpgsign", "false")):
            self.git("config", k, v)
        return self.sync()

    def sync(self):
        """The remote's tip. A branch that does not exist yet is told apart from a remote that did not answer."""
        r = self.git("ls-remote", "--exit-code", "origin", f"refs/heads/{self.name}", check=False)
        if r.returncode == 2:
            self.tip = None
        elif r.returncode:
            raise RuntimeError(f"the remote did not answer: {r.stderr.decode(errors='replace').strip()[-200:]}")
        else:
            self.git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f"refs/heads/{self.name}")
            self.tip = self.out("rev-parse", "FETCH_HEAD")
        return self

    def blob(self, path):
        row = self.out("ls-tree", self.tip, "--", path) if self.tip else ""
        return row.split()[2] if row else None

    def publish(self, path, raw, message, attempts=4) -> dict:
        """{state, durable_ms, commit, tries}. Durable = the remote branch was read again and holds these bytes at this path."""
        want = self.out("hash-object", "-w", "--stdin", data=raw)
        for i in range(1, attempts + 1):
            if i > 1:
                self.sync()                                                      # someone pushed first: build on their commit
            if self.blob(path) not in (None, want):
                return {"state": "refused: already stored with other bytes", "durable_ms": None, "commit": None, "tries": i}
            if self.blob(path) is None:
                self.git("read-tree", *([self.tip] if self.tip else ["--empty"]))
                self.git("update-index", "--add", "--cacheinfo", f"100644,{want},{path}")
                tree = self.out("write-tree", "--missing-ok")
                commit = self.out("commit-tree", tree, *(["-p", self.tip] if self.tip else []), "-m", message)
                self.git("push", "-q", "origin", f"{commit}:refs/heads/{self.name}", check=False)
            self.sync()
            if self.blob(path) == want:
                return {"state": "durable", "durable_ms": self.clock(), "commit": self.tip, "tries": i}
        return {"state": "not confirmed", "durable_ms": None, "commit": None, "tries": attempts}


# ------------------------------------------------------------------------------------------------------------- commands
def raw_of(doc):
    return (E.canon(doc) + "\n").encode()


def slot_path(slot_ms):
    t = E.epoch_ms(slot_ms)
    return f"books/{t:%Y-%m}/{t:%d}/{t:%Y%m%dT%H%MZ}.json"


def next_slot(t_ms):
    return (t_ms // QUARTER + 1) * QUARTER


def run_meta():
    g = os.environ.get
    return {"where": "github" if g("GITHUB_ACTIONS") == "true" else "local", "run_id": g("GITHUB_RUN_ID"), "attempt": g("GITHUB_RUN_ATTEMPT"),
            "event": g("GITHUB_EVENT_NAME"), "code_commit": g("GITHUB_SHA")}


def run(slot_ms, url) -> int:
    work = Path(tempfile.mkdtemp(prefix="spot-book-"))
    try:
        br = DataBranch(url, work / "branch").open()
        if br.blob(slot_path(slot_ms)):
            print("already recorded; nothing to do")
            return 0
        doc = capture(slot_ms, run=run_meta())
        pub = br.publish(slot_path(slot_ms), raw_of(doc), f"Spot books {doc['slot_utc']}: {doc['state']}")
        print(json.dumps({"slot": doc["slot_utc"], "state": doc["state"], "on_time": doc["on_time"], "publication": pub}))
        return 0 if pub["state"] == "durable" and not doc["state"].startswith(("failed", "missed")) else 1
    finally:
        shutil.rmtree(work, ignore_errors=True)


def rehearse(out) -> dict:
    """The same capture, taken now instead of a minute before the coming quarter hour, and written locally. Nothing is pushed."""
    t = now_ms()
    doc = capture(next_slot(t), sleep=lambda s: None if s > 5 else time.sleep(s), run=run_meta())
    f = Path(out) / slot_path(doc["slot_ms"])
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(raw_of(doc))
    return doc


def dispatch(opener=urllib.request.urlopen, now=None) -> int:
    """Start the next quarter hour's run once. Stopped by setting the repository variable SPOT_BOOK to `off`."""
    if (os.environ.get("SPOT_BOOK") or "").strip().lower() == "off":
        print("spot book: off (repository variable SPOT_BOOK)")
        return 0
    slot = E.iso(E.epoch_ms(next_slot(now or now_ms())))
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}
    api = f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/spot-book.yml"
    with opener(urllib.request.Request(f"{api}/runs?per_page=20", headers=head), timeout=15) as r:
        if any(slot in (x.get("display_title") or "") for x in json.loads(r.read()).get("workflow_runs", [])):
            print(f"spot book: {slot} already started")
            return 0
    body = json.dumps({"ref": "main", "inputs": {"slot": slot}}).encode()
    with opener(urllib.request.Request(f"{api}/dispatches", data=body, method="POST", headers=head), timeout=15) as r:
        print(f"spot book: started for {slot} (HTTP {r.status})")
    return 0


def main(argv) -> int:
    cmd = argv[0] if argv else ""
    arg = lambda k: argv[argv.index(k) + 1] if k in argv else None                    # noqa: E731
    if cmd == "run":
        s = int(E.instant(arg("--slot")).timestamp() * 1000) if arg("--slot") else next_slot(now_ms())
        if s % QUARTER:
            print("a slot is a quarter hour")
            return 2
        return run(s, os.environ["SPOT_BOOK_REMOTE"])
    if cmd == "rehearse":
        d = rehearse(arg("--out"))
        print(json.dumps({"slot": d["slot_utc"], "state": d["state"], **{f"imbalance_{bp}bp": pooled(d, bp) for bp in (50, 100, 200, 250)}}))
        return 0
    if cmd == "dispatch":
        return dispatch()
    if cmd == "coverage":
        print(json.dumps(coverage(arg("--dir")), indent=1))
        return 0
    print("usage: spot_book run|rehearse|dispatch|coverage")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
