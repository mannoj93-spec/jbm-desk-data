"""dir1_capture - an isolated capture of DIR1's three required inputs, taken early enough for the hour (dir1-capture-1.0.0,
repo 2.34.0). SHADOW ONLY: DIR1 stays prepared; nothing here registers, scores or publishes a forecast to main.

Why. The collector was never timed for the hour. Its snapshot is taken seconds before it, its prices seconds after it, and
that offset drifts as the repository checkout slows (research_tools/dir1_coverage.py measures all of it), so the frozen
panel reads the previous run's bars and an older depth. Moving the collector would move every study's inputs. This job
takes only what DIR1 needs, on its own clock and in its own branch, and leaves the collector alone.

Order, for a decision at T (PLAN). The flow window is the 15 closed minutes ending FLOW_END_S before T.
    T-150 s   order book: inside that window, so the frozen panel's "nearest to the window" rule picks this one
    T-117 s   the closed 1m bars and the 5m open-interest history (three stamps observed Dec 22 2026 appeared 82, 140 and 201 s
              late; the plan stays inside 900 s for a lag up to 783 s)
    then      one file per decision, content-hashed, pushed and read back: only that read-back is first durable availability
No limit is relaxed: the 900 s of the protocol and the frozen panel-1.1.0 judge the result.

Safety. Two attempts per source inside a fixed budget; a 429 or 418 ends that source for the hour (never hammered); a failed
source leaves the others stored with their own states; a decision already captured is never overwritten; a run that starts too
late records a miss and captures nothing. The branch (`dir1-shadow-data`) is not main: no writer, checkout, lock or report of
production sees it.

    python -m research_tools.dir1_capture run [--decision ISO]   wait, capture, publish to the shadow branch, run the baseline arm
    python -m research_tools.dir1_capture rehearse --out DIR [--decision ISO]   the same without any push (observed, not durable)
    python -m research_tools.dir1_capture dispatch               from the recovery dispatcher: start this hour's run once
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lab.data import Store                                # noqa: E402
from research_tools import dir1_runner as RN              # noqa: E402
from research_tools import directional as D               # noqa: E402
from research_tools import evidence_contract as E         # noqa: E402
from research_tools import panel as P                     # noqa: E402

VERSION = "dir1-capture-1.0.0"
SCHEMA = "dir1-capture/1"
BRANCH = "dir1-shadow-data"
PROTOCOL = ROOT / "research/registrations/dir1-prepared/protocol.json"
BN = "https://www.binance.com"
HOUR, MIN = 3_600_000, 60_000
FLOW_END_S = 120
PLAN = {"depth_at_s": 150, "bars_at_s": 117, "latest_start_s": 155, "budget_s": {"depth": 20, "bars": 25, "oi": 25}, "attempts": 2,
        "bars_limit": 100, "oi_limit": 20}
SOURCES = {"depth": "/fapi/v1/depth?symbol=BTCUSDT&limit=1000",
           "bars": f"/fapi/v1/klines?symbol=BTCUSDT&interval=1m&limit={PLAN['bars_limit']}",
           "oi": f"/futures/data/openInterestHist?symbol=BTCUSDT&period=5m&limit={PLAN['oi_limit']}"}


def now_ms():
    return int(time.time() * 1000)


def http(path, timeout):
    """(status, body bytes). Raises on transport failure."""
    req = urllib.request.Request(BN + path, headers={"User-Agent": "jbm-desk dir1-shadow"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()[:300]


# --------------------------------------------------------------------------------------------------- one source
def fetch(name, stop_ms, get=http, clock=now_ms, sleep=time.sleep) -> dict:
    """One source within its budget. {state: ok | failed | rate-limited, attempts, t_sent, t_ret, sha256, body}."""
    tries, why = 0, "no time left"
    while tries < PLAN["attempts"] and clock() < stop_ms:
        tries += 1
        sent = clock()
        try:
            code, raw = get(SOURCES[name], max(1.0, min(10.0, (stop_ms - sent) / 1000)))
        except Exception as exc:                                                 # noqa: BLE001 - recorded, never hidden
            why = type(exc).__name__
            sleep(1)
            continue
        got = clock()
        if code in (418, 429):
            return {"state": "rate-limited", "reason": f"HTTP {code}", "attempts": tries, "t_sent": sent, "t_ret": got}
        if code != 200:
            why = f"HTTP {code}"
            sleep(1)
            continue
        try:
            body = parse(name, json.loads(raw), got)
        except (ValueError, TypeError, KeyError, IndexError) as exc:
            why = f"malformed: {type(exc).__name__}: {str(exc)[:80]}"
            continue
        return {"state": "ok", "attempts": tries, "t_sent": sent, "t_ret": got, "sha256": hashlib.sha256(raw).hexdigest(), "body": body}
    return {"state": "failed", "reason": why, "attempts": tries, "t_sent": None, "t_ret": None}


def parse(name, js, got):
    """The collector's own stored shapes, validated. A bar still forming at retrieval is dropped, never stored as closed."""
    if isinstance(js, dict) and "code" in js and "msg" in js:
        raise ValueError(f"error body {js['code']}")
    if name == "depth":
        from collector import depth_bands
        if not js["bids"] or not js["asks"]:
            raise ValueError("an empty side of the book")
        out = depth_bands(js["bids"], js["asks"])
        ev = js.get("E") or js.get("T")
        if not isinstance(ev, int):
            raise ValueError("no exchange event time")
        out.update(t_event=ev, t_ret=got, st="ok")
        return out
    if name == "bars":
        rows = [[int(k[0]), *(float(k[i]) for i in (1, 2, 3, 4, 5, 7)), int(k[8]), float(k[9]), float(k[10])] for k in js if int(k[0]) + MIN <= got]
        if len(rows) < 16 or any(b[0] - a[0] != MIN for a, b in zip(rows, rows[1:])):
            raise ValueError("bars missing or out of order")
        if any(not r[3] <= min(r[1], r[4]) <= max(r[1], r[4]) <= r[2] or r[5] < 0 for r in rows):
            raise ValueError("an impossible bar")
        return rows
    rows = [{"t": int(r["timestamp"]), "f": {"sumOpenInterest": float(r["sumOpenInterest"]), "sumOpenInterestValue": float(r["sumOpenInterestValue"])}} for r in js]
    if not rows or any(b["t"] <= a["t"] for a, b in zip(rows, rows[1:])) or any(r["t"] > got for r in rows):
        raise ValueError("open-interest rows missing, repeated or dated ahead")
    return rows


def capture(decision_ms, get=http, clock=now_ms, sleep=time.sleep, run=None) -> dict:
    """Wait for each source's moment and take it. Late start: nothing is captured and the slot is a recorded miss."""
    t0 = clock()
    doc = {"schema": SCHEMA, "version": VERSION, "decision_utc": E.iso(E.epoch_ms(decision_ms)), "decision_ms": decision_ms, "plan": PLAN,
           "flow_end_s": FLOW_END_S, "run": run or {}, "started_ms": t0, "parts": {}}
    if t0 > decision_ms - PLAN["latest_start_s"] * 1000:
        doc["state"] = "missed: started late"
        return _seal(doc, clock)

    def until(s):
        wait = (decision_ms - s * 1000 - clock()) / 1000
        if wait > 0:
            sleep(wait)
    until(PLAN["depth_at_s"])
    doc["parts"]["depth"] = fetch("depth", clock() + PLAN["budget_s"]["depth"] * 1000, get, clock, sleep)
    until(PLAN["bars_at_s"])
    for k in ("bars", "oi"):
        doc["parts"][k] = fetch(k, clock() + PLAN["budget_s"][k] * 1000, get, clock, sleep)
    bad = [k for k, v in doc["parts"].items() if v["state"] != "ok"]
    doc["state"] = "captured" if not bad else "partial: " + ", ".join(f"{k} {doc['parts'][k]['state']}" for k in bad)
    return _seal(doc, clock)


def _seal(doc, clock):
    doc["observed_at"] = clock()
    doc["sha256"] = E.content_sha256({k: v for k, v in doc.items() if k != "sha256"})
    return doc


def verify(doc) -> bool:
    return isinstance(doc, dict) and doc.get("schema") == SCHEMA and doc.get("sha256") == E.content_sha256({k: v for k, v in doc.items() if k != "sha256"})


# --------------------------------------------------------------------------------------- the frozen panel on a capture
class CaptureStore(Store):
    """lab/data.Store with one capture laid over a base (or over nothing). The capture's rows become usable at
    `available_ms`: the verified read-back in production, the local write time in a rehearsal - the caller says which."""

    def __init__(self, base, doc, available_ms, cutoff=None):
        super().__init__(base, cutoff)
        self.extra = {}
        p = doc["parts"]
        at = available_ms
        if at is None:
            return
        if (p.get("bars") or {}).get("state") == "ok":
            rows = p["bars"]["body"]
            self.extra["data/prices/binance_klines_1m_BTCUSDT_perp/*.jsonl"] = [
                {"t": rows[0][0], "t_last": rows[-1][0], "observed_at": at, "fields": ["t", "o", "h", "l", "c", "v", "qv", "n", "tbv", "tbqv"], "bars": rows}]
        if (p.get("depth") or {}).get("state") == "ok":
            self.extra["data/snap/*.jsonl"] = [{"t": p["depth"]["body"]["t_event"], "observed_at": at, "depth_binance_usdt": p["depth"]["body"], "source": VERSION}]
        if (p.get("oi") or {}).get("state") == "ok":
            self.extra["data/series/binance_openInterestHist_5m/*.jsonl"] = [dict(r, observed_at=at) for r in p["oi"]["body"]]

    def _rows(self, pattern):
        return super()._rows(pattern) + self.extra.get(pattern, [])


class CapturePanelSource:
    """The panel row DIR1 would see. The three required families come from the capture; funding and basis, which a capture does
    not carry, come from the collector's store when one is given, each with its own clocks."""

    def __init__(self, doc, available_ms, base=None, instrument="Binance USD-M BTCUSDT perpetual"):
        self.doc, self.at, self.base, self.instrument = doc, available_ms, base, instrument

    def row_at(self, decision_ms):
        t0 = time.monotonic()
        with tempfile.TemporaryDirectory() as empty:
            row = P.build(CaptureStore(empty, self.doc, self.at, decision_ms), decision_ms, decision_ms + 1)["rows"][0]
        if self.base:
            other = P.build(Store(self.base, cutoff=decision_ms), decision_ms, decision_ms + 1)["rows"][0]
            for fam in ("funding_dispersion", "spot_perp_basis"):
                row["state"][fam] = other["state"][fam]
                for k in P.FEATURES[fam]:
                    row["features"].pop(k, None)
                    row["fstate"][k] = other["fstate"].get(k)
                    if k in other["features"]:
                        row["features"][k] = other["features"][k]
            for s in ("funding_estimate", "basis", "snapshot"):
                row["inputs"]["sources"].pop(s, None)
                if s in other["inputs"].get("sources", {}):
                    row["inputs"]["sources"][s] = other["inputs"]["sources"][s]
        return row, {"panel_version": P.VERSION, "policy_sha256": P.policy_sha256(), "build_s": round(time.monotonic() - t0, 3), "capture": self.doc["sha256"]}


def judge(row, proto) -> dict:
    """Whether a panel row meets DIR1's prepared input rule: every required feature eligible and within the 900 s."""
    req, limit = proto["inputs"]["required"], proto["inputs"]["max_input_age_s"]
    ok, why = P.eligible(row, req)
    ages = {k: RN.feature_age_s(row, k) for k in req}
    old = [f"{k}: age {ages[k]} s over {limit} s" for k in req if ages[k] is None or ages[k] > limit]
    return {"eligible": ok and not old, "ages_s": ages, "reasons": why + ([] if why else old)}


# -------------------------------------------------------------------------------------------------- the shadow branch
class Branch:
    """A small clone of the shadow branch. publish() pushes one new file and returns when it was read back from the remote with
    the same bytes; it never overwrites, never force-pushes and never touches main."""

    def __init__(self, url, work, name=BRANCH, clock=now_ms):
        if name in ("main", "master"):
            raise ValueError("the shadow branch is never main")
        self.url, self.dir, self.name, self.clock = url, Path(work), name, clock

    def git(self, *a, timeout=25, check=True):
        r = subprocess.run(["git", "-C", str(self.dir), *a], capture_output=True, text=True, timeout=timeout)
        if check and r.returncode:
            raise RuntimeError(f"git {a[0]}: {r.stderr.strip()[-200:]}")
        return r

    def open(self):
        self.dir.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q", "-b", self.name)
        self.git("remote", "add", "origin", self.url, check=False)
        if self.git("fetch", "-q", "--depth", "1", "origin", self.name, check=False).returncode == 0:
            self.git("reset", "-q", "--hard", "FETCH_HEAD")
        for k, v in (("user.name", "dir1-shadow"), ("user.email", "dir1-shadow@users.noreply.github.com"), ("commit.gpgsign", "false")):
            self.git("config", k, v)
        return self

    def has(self, path):
        return (self.dir / path).exists()

    def publish(self, files: dict, message, attempts=3) -> dict:
        """files: {path: bytes}; a path that exists with other bytes is refused. {state, durable_ms, commit, tries}."""
        want = {p: hashlib.sha256(b).hexdigest() for p, b in files.items()}
        for i in range(1, attempts + 1):
            for p, b in files.items():
                f = self.dir / p
                if f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() != want[p]:
                    return {"state": "refused: already stored with other bytes", "path": p, "durable_ms": None, "tries": i}
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(b)
                self.git("add", p)
            if self.git("diff", "--cached", "--quiet", check=False).returncode:
                self.git("commit", "-q", "-m", message)
            pushed = self.git("push", "-q", "origin", f"HEAD:refs/heads/{self.name}", check=False)
            got = self.git("fetch", "-q", "--depth", "5", "origin", self.name, check=False).returncode == 0
            if got and {p: self._remote_sha(p) for p in files} == want:
                return {"state": "durable", "durable_ms": self.clock(), "commit": self.git("rev-parse", "FETCH_HEAD").stdout.strip(), "tries": i}
            if pushed.returncode == 0 or not got:
                continue
            self.git("reset", "-q", "--hard", "FETCH_HEAD")                     # another run pushed first: put ours on top of it
        return {"state": "not confirmed", "durable_ms": None, "tries": attempts}

    def _remote_sha(self, path):
        r = subprocess.run(["git", "-C", str(self.dir), "show", f"FETCH_HEAD:{path}"], capture_output=True, timeout=25)
        return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


def _raw(doc):
    return (E.canon(doc) + "\n").encode()


def capture_path(decision_ms):
    t = E.epoch_ms(decision_ms)
    return f"captures/{t:%Y-%m}/{t:%Y%m%dT%H%MZ}.json"


def slot_path(decision_ms):
    t = E.epoch_ms(decision_ms)
    return f"slots/{t:%Y-%m}/{t:%Y%m%dT%H%MZ}.json"


# --------------------------------------------------------------------------------------------------------- one slot
def slot(decision_ms, doc, available_ms, basis, proto, base=None, publish=None, clock=now_ms) -> dict:
    """The slot's record: capture, durable availability, the frozen panel's verdict, and the baseline arm end to end through the
    guarded runner in fixture mode (nothing it writes is a registration). `publish(record)` pushes the forecast and returns the
    verified time."""
    src = CapturePanelSource(doc, available_ms, base)
    row, info = src.row_at(decision_ms)
    v = judge(row, proto)
    out = {"schema": "dir1-shadow-slot/1", "version": VERSION, "decision_utc": doc["decision_utc"], "decision_ms": decision_ms, "capture_state": doc["state"],
           "capture_sha256": doc["sha256"], "observed_s_before": round((decision_ms - doc["observed_at"]) / 1000, 1), "availability_basis": basis,
           "available_s_before": None if available_ms is None else round((decision_ms - available_ms) / 1000, 1),
           "eligible": v["eligible"], "ages_s": v["ages_s"], "reasons": v["reasons"], "panel_build_s": info["build_s"],
           "sources": row["inputs"].get("sources"), "features": {k: row["features"].get(k) for k in proto["inputs"]["required"]}, "run": doc["run"],
           "baseline": None, "statistical": "not commissioned: no trained artifact is frozen", "frontier": "not commissioned"}
    if v["eligible"]:
        wait = (decision_ms - clock()) / 1000
        if wait > 0:
            time.sleep(wait)                                                    # the arm decides at T, never before
        t1 = clock()
        p = _baseline(proto, src, decision_ms)
        out["baseline"] = dict(p, inferred_ms=clock(), inference_s=round((clock() - t1) / 1000, 3))
        if publish:
            pub = publish({"decision_utc": doc["decision_utc"], "arm": "baseline", "shadow": True, "p_up": p["p_up"], "capture_sha256": doc["sha256"]})
            out["baseline"]["published"] = pub
            out["baseline"]["published_s_after"] = None if not pub.get("durable_ms") else round((pub["durable_ms"] - decision_ms) / 1000, 1)
            out["baseline"]["on_time"] = bool(pub.get("durable_ms")) and pub["durable_ms"] <= decision_ms + proto["publication"]["deadline_s"] * 1000
    return out


def _baseline(proto, src, decision_ms):
    """The deterministic arm through dir1_runner.DIR1Runner in fixture mode, on a clock that starts at the decision."""
    class Clock:
        m0 = time.monotonic()

        def __call__(self):
            return E.iso(E.epoch_ms(decision_ms + int((time.monotonic() - self.m0) * 1000)))
    c = Clock()
    with tempfile.TemporaryDirectory() as d:
        main_ = RN.FixtureMain(c)
        r = RN.DIR1Runner(proto, Path(d), "fixture", {"baseline": RN.CallableAdapter("baseline", D.baseline_arm(proto))}, main_, main_, src, c)
        st = r.run(decision_ms)
        inf = next((h["data"] for h in r.log.history(D.opp_id(proto, decision_ms, "baseline")) if h["state"] in ("forecast", "abstention")), {})
    return {"runner_state": st.get("baseline"), "p_up": inf.get("p_up")}


def run_meta():
    g = os.environ.get
    return {"where": "github" if g("GITHUB_ACTIONS") == "true" else "local", "run_id": g("GITHUB_RUN_ID"), "attempt": g("GITHUB_RUN_ATTEMPT"),
            "event": g("GITHUB_EVENT_NAME"), "code_commit": g("GITHUB_SHA"), "origin": g("DESK_DISPATCH_ORIGIN")}


def next_decision(t_ms):
    return (t_ms // HOUR + 1) * HOUR


def run(decision_ms, url, base=None) -> int:
    proto = json.loads(PROTOCOL.read_text())
    work = Path(tempfile.mkdtemp(prefix="dir1-shadow-"))
    try:
        br = Branch(url, work / "branch").open()
        if br.has(slot_path(decision_ms)):
            print("already recorded; nothing to do")
            return 0
        if br.has(capture_path(decision_ms)):
            print("this decision was captured by an earlier run; it is never captured twice")
            return 0
        doc = capture(decision_ms, run=run_meta())
        d = E.epoch_ms(decision_ms)
        pub = br.publish({capture_path(decision_ms): _raw(doc)}, f"DIR1 shadow capture {d:%Y-%m-%dT%H:%MZ}: {doc['state']}")
        rec = slot(decision_ms, doc, pub["durable_ms"], "first verified read-back from the shadow branch", proto, base,
                   lambda r: br.publish({f"forecasts/{d:%Y-%m}/{d:%Y%m%dT%H%MZ}-baseline.json": _raw(r)}, f"DIR1 shadow baseline {d:%Y-%m-%dT%H:%MZ}"))
        rec["capture_publication"] = pub
        done = br.publish({slot_path(decision_ms): _raw(rec)}, f"DIR1 shadow slot {d:%Y-%m-%dT%H:%MZ}: {'eligible' if rec['eligible'] else 'unavailable'}")
        print(json.dumps({k: rec[k] for k in ("decision_utc", "capture_state", "eligible", "ages_s", "available_s_before", "reasons")}))
        return 0 if done["state"] == "durable" else 1
    finally:
        shutil.rmtree(work, ignore_errors=True)


def rehearse(decision_ms, out) -> dict:
    """The same capture and verdict with no push. Availability is the local write time and says so."""
    proto, out = json.loads(PROTOCOL.read_text()), Path(out)
    doc = capture(decision_ms, run=run_meta())
    rec = slot(decision_ms, doc, doc["observed_at"], "local write time (rehearsal: not durable, not on GitHub)", proto)
    for p, d in ((capture_path(decision_ms), doc), (slot_path(decision_ms), rec)):
        f = out / p
        if f.exists():
            raise RuntimeError(f"{p} exists; a slot is captured once")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(_raw(d))
    return rec


def dispatch(opener=urllib.request.urlopen, now=None) -> int:
    """Start this hour's shadow run once, from the :42 dispatcher. Off unless DIR1_SHADOW is `on`."""
    if os.environ.get("DIR1_SHADOW") != "on":
        print("dir1 shadow: off (repository variable DIR1_SHADOW is not `on`)")
        return 0
    t = now or now_ms()
    d = next_decision(t)
    lead = (d - t) / 60_000
    if not 6 <= lead <= 22:
        print(f"dir1 shadow: {lead:.0f} min before the hour; the :42 dispatch starts it")
        return 0
    token, repo = os.environ["GITHUB_TOKEN"], os.environ["GITHUB_REPOSITORY"]
    iso = E.iso(E.epoch_ms(d))
    head = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    api = f"https://api.github.com/repos/{repo}/actions/workflows/dir1-shadow.yml"
    with opener(urllib.request.Request(f"{api}/runs?per_page=20", headers=head), timeout=15) as r:
        if any(iso in (x.get("display_title") or "") for x in json.loads(r.read()).get("workflow_runs", [])):
            print(f"dir1 shadow: {iso} already started")
            return 0
    body = json.dumps({"ref": "main", "inputs": {"decision": iso}}).encode()
    with opener(urllib.request.Request(f"{api}/dispatches", data=body, method="POST", headers=head), timeout=15) as r:
        print(f"dir1 shadow: started for {iso} (HTTP {r.status})")
    return 0


def main(argv) -> int:
    cmd = argv[0] if argv else ""
    arg = lambda k: argv[argv.index(k) + 1] if k in argv else None                    # noqa: E731
    d = int(E.instant(arg("--decision")).timestamp() * 1000) if arg("--decision") else next_decision(now_ms())
    if cmd in ("run", "rehearse") and d % HOUR and "--grid15" not in argv:
        print("a DIR1 decision is a full hour")
        return 2
    if cmd == "run":
        return run(d, os.environ["DIR1_SHADOW_REMOTE"], ROOT if (ROOT / "data/snap").is_dir() else None)
    if cmd == "rehearse":
        r = rehearse(d, arg("--out"))
        print(json.dumps({k: r[k] for k in ("decision_utc", "capture_state", "eligible", "ages_s", "observed_s_before", "reasons")}))
        return 0
    if cmd == "dispatch":
        return dispatch()
    print("usage: dir1_capture run|rehearse|dispatch")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
