"""dir1_coverage - DIR1's inputs, decision by decision: what was read, how old it was, why (dir1-coverage-1.0.0, repo 2.34.0).
Availability and latency only: no return, label or forecast is read here, so nothing can be tuned on an outcome.

One row per scheduled decision, none dropped. It rebuilds the frozen panel (panel-1.1.0) as of the decision and records, for
each required source, the event it read, when the collector wrote it, how old it was, and the newer thing that existed:

  newest depth   the newest order-book snapshot usable at T, how far it lay from the flow window, and why it was not used
  straddle       the collector run in progress at T: its snapshot was already usable, its prices were not yet
  causes         each cause that by itself makes the row ineligible under the prepared 900 s rule; they overlap and are counted
                 separately
      prices-after-decision     a run's snapshot was usable at T but that run's 1m bars were written after T
      run-after-decision        this hour's run had not even taken its snapshot by T (dispatch, queue or checkout delay)
      depth-choice              a newer, usable, aligned snapshot within the limit existed; the rule took one further back because
                                it is "nearest to the flow window", and any snapshot inside the window is at distance zero
      depth-between-runs        no snapshot was both within the limit and aligned with the window that could be read
      oi-lag                    the newest usable open-interest pair was older than the limit
      missing-source, incomplete-window, malformed      as the panel states them; a zero is a value, never one of these

Clocks. `avail` is when the collector wrote a row on its runner. The commit that made it durable came later; that lag is in
commit_lag() and is not subtracted here (the panel's own rule is `avail`), so these are the panel's ages, not a remote reader's.

    python -m research_tools.dir1_coverage --end ISO --hours N [--out DIR] [--slots DIR]
"""
from __future__ import annotations

import argparse
import collections
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lab.data import Store                               # noqa: E402
from research_tools import evidence_contract as E        # noqa: E402
from research_tools import panel as P                    # noqa: E402
from research_tools.dir1_capture import judge            # noqa: E402

VERSION = "dir1-coverage-1.0.0"
HOUR, MIN = 3_600_000, 60_000
PROTOCOL = ROOT / "research/registrations/dir1-prepared/protocol.json"
PAUSE_SHARE, PAUSE_WINDOW = 0.20, 24


def quantile(xs, p):
    xs = sorted(xs)
    return None if not xs else xs[min(len(xs) - 1, int(p * len(xs)))]


def dist(xs):
    xs = [x for x in xs if x is not None]
    return {"n": len(xs), "p50": quantile(xs, .5), "p90": quantile(xs, .9), "p95": quantile(xs, .95), "max": max(xs) if xs else None}


def _gap(m, w0, w1):
    return 0 if w0 <= m <= w1 else min(abs(m - w0), abs(m - w1))


def table(store, start_ms, end_ms, step_ms=HOUR, proto=None) -> list:
    """store: a lab Store with its cutoff at or after end_ms (each row still uses only what was usable at its own T)."""
    proto = proto or json.loads(PROTOCOL.read_text())
    limit = proto["inputs"]["max_input_age_s"]
    pn = P.build(store, start_ms, end_ms)
    snaps = P._Avail(P._snap_items(store))
    batches = sorted((b["observed_at"], b["t_last"] + MIN) for b in store._rows("data/prices/binance_klines_1m_BTCUSDT_perp/*.jsonl") if b.get("observed_at"))
    out = []
    for r in pn["rows"]:
        T = r["t"]
        if T % step_ms:
            continue
        v, src = judge(r, proto), r["inputs"].get("sources", {})
        end = E.maybe_instant(r["inputs"].get("perp_window_end_utc"))
        w1 = None if end is None else int(end.timestamp() * 1000)
        w0 = None if w1 is None else w1 - P.WINDOW * MIN
        near = None
        for t, a, s in snaps.recent(T, 3):
            if s.get("depth_binance_usdt"):
                m = P._measured(s, "depth_binance_usdt")
                near = {"measured_utc": E.iso(E.epoch_ms(m)), "avail_utc": E.iso(E.epoch_ms(a)), "age_s": (T - m) // 1000,
                        "window_gap_s": None if w0 is None else _gap(m, w0, w1) // 1000}
                near["aligned"] = near["window_gap_s"] is not None and near["window_gap_s"] <= P.DEPTH_ALIGN // 1000
                near["used"] = src.get("depth", {}).get("t_utc") == P.iso(m)
                break
        # an aligned snapshot inside the limit, whichever the rule took
        better = any(s.get("depth_binance_usdt") and T - (m := P._measured(s, "depth_binance_usdt")) <= limit * 1000 and w0 is not None
                     and _gap(m, w0, w1) <= P.DEPTH_ALIGN for _, _, s in snaps.recent(T, 6))
        late = next((o for o, _ in batches if T < o <= T + 5 * MIN), None)
        straddle = bool(late and near and near["age_s"] < 240)
        behind = bool(late and near and near["age_s"] >= 240)
        causes = []
        old = lambda k: (src.get(k, {}).get("age_s") or 0) > limit                       # noqa: E731
        if straddle and (old("perp_window") or old("oi")):
            causes.append("prices-after-decision")
        if behind:
            causes.append("run-after-decision")
        if old("depth") or src.get("depth", {}).get("state") in ("stale", "misaligned"):
            causes.append("depth-choice" if better else "depth-between-runs")
        if old("oi"):
            causes.append("oi-lag")
        for k in ("perp_window", "depth", "oi"):
            st = src.get(k, {}).get("state")
            if st in ("missing", "malformed", "incomplete"):
                causes.append({"missing": "missing-source", "incomplete": "incomplete-window"}.get(st, st))
        out.append({"decision_utc": r["t_utc"], "decision_ms": T, "eligible": v["eligible"], "ages_s": v["ages_s"], "reasons": v["reasons"],
                    "causes": sorted(set(causes)) if not v["eligible"] else [],
                    "flow_window_utc": None if w0 is None else [E.iso(E.epoch_ms(w0)), E.iso(E.epoch_ms(w1))],
                    "sources": {k: src.get(k) for k in ("perp_window", "depth", "oi")}, "oi_pair_utc": r["inputs"].get("oi_window_utc"),
                    "newest_depth": near, "run_prices_written_s_after": None if not late else round((late - T) / 1000, 1),
                    "zero_values": [k for k in proto["inputs"]["required"] if r["features"].get(k) == 0]})
    return out


def pause(flags) -> dict:
    """The protocol's rolling rule: more than 20% unavailable or missed over any 24 scheduled hours pauses the stream."""
    w = [(i, sum(not f for f in flags[i - PAUSE_WINDOW:i]) / PAUSE_WINDOW) for i in range(PAUSE_WINDOW, len(flags) + 1)]
    bad = [i for i, s in w if s > PAUSE_SHARE]
    return {"windows": len(w), "windows_over_20pct": len(bad), "worst_share": None if not w else round(max(s for _, s in w), 4), "would_pause": bool(bad),
            "note": None if w else "fewer than 24 scheduled hours: the rule cannot be applied yet"}


def summary(rows) -> dict:
    by_day = collections.OrderedDict()
    for r in rows:
        d = by_day.setdefault(r["decision_utc"][:10], [0, 0])
        d[0] += r["eligible"]
        d[1] += 1
    src = lambda k: [((r["sources"] or {}).get(k) or {}) for r in rows]                 # noqa: E731
    first = [min(r["ages_s"], key=lambda k: -(r["ages_s"][k] or 0)) for r in rows if not r["eligible"] and any(r["ages_s"].values())]
    return {"version": VERSION, "scheduled": len(rows), "eligible": sum(r["eligible"] for r in rows),
            "coverage": round(sum(r["eligible"] for r in rows) / len(rows), 4) if rows else None,
            "age_s": {k: dist([x.get("age_s") for x in src(k)]) for k in ("perp_window", "depth", "oi")},
            "source_states": {k: dict(collections.Counter(x.get("state", "missing") for x in src(k))) for k in ("perp_window", "depth", "oi")},
            "over_limit": {k: sum((x.get("age_s") or 10**9) > 900 for x in src(k)) for k in ("perp_window", "depth", "oi")},
            "newest_depth_age_s": dist([(r["newest_depth"] or {}).get("age_s") for r in rows]),
            "causes": dict(collections.Counter(c for r in rows for c in r["causes"]).most_common()),
            "cause_sets": {" + ".join(k) or "none named": n for k, n in collections.Counter(tuple(r["causes"]) for r in rows if not r["eligible"]).most_common()},
            "oldest_feature": dict(collections.Counter(first)), "by_day": {d: f"{a}/{n}" for d, (a, n) in by_day.items()},
            "pause_rule": pause([r["eligible"] for r in rows])}


def clocks(store, start_ms, end_ms) -> dict:
    """Coverage of the four offsets on the panel's 15-minute grid, by availability alone. A comparison, not a choice."""
    out = {}
    pn = table(store, start_ms, end_ms, 15 * MIN)
    for off in (0, 15, 30, 45):
        rs = [r for r in pn if r["decision_ms"] % HOUR == off * MIN]
        out[f":{off:02d}"] = {"eligible": sum(r["eligible"] for r in rs), "scheduled": len(rs),
                              "median_age_s": {k: quantile([r["sources"][k]["age_s"] for r in rs if r["sources"][k] and r["sources"][k]["age_s"] is not None], .5) for k in ("perp_window", "depth", "oi")}}
    return out


def drift(store, start_ms, end_ms) -> dict:
    """By week: the snapshot's age at the hour and how long after it that run's prices landed. When the second is positive the
    hour reads the previous run; when the first reaches zero the snapshot is lost to the hour as well."""
    wk = collections.OrderedDict()
    for r in table(store, start_ms, end_ms):
        w = wk.setdefault(E.iso(E.epoch_ms(start_ms + (r["decision_ms"] - start_ms) // (7 * 24 * HOUR) * 7 * 24 * HOUR))[:10], {"snap": [], "late": [], "perp": [], "ok": 0, "n": 0})
        w["snap"].append((r["newest_depth"] or {}).get("age_s"))
        w["perp"].append((r["sources"]["perp_window"] or {}).get("age_s"))
        w["late"].append(r["run_prices_written_s_after"])
        w["ok"] += r["eligible"]
        w["n"] += 1
    return {k: {"eligible": f"{w['ok']}/{w['n']}", "newest_depth_age_s_p50": quantile([x for x in w["snap"] if x is not None], .5),
                "perp_age_s_p50": quantile([x for x in w["perp"] if x is not None], .5),
                "hours_with_prices_landing_just_after": sum(x is not None for x in w["late"])} for k, w in wk.items()}


def commit_lag(base, limit=400) -> dict:
    """Seconds from the collector's write to its commit on main (committer clock; the push is later still). From git history."""
    r = subprocess.run(["git", "-C", str(base), "log", f"-{limit}", "--format=%H %ct", "--", "data/runs"], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip():
        return {"n": 0, "note": "no git history here"}
    commits = sorted(int(x.split()[1]) for x in r.stdout.splitlines())
    seen = [json.loads(x).get("observed_at") for p in sorted((Path(base) / "data/runs").glob("*.jsonl"))[-1:] for x in p.read_text().splitlines()]
    seen = sorted(s for s in seen if s and s / 1000 >= commits[0])
    lags, i = [], 0
    for s in seen:
        while i < len(commits) and commits[i] * 1000 < s - 1000:
            i += 1
        if i < len(commits) and commits[i] - s / 1000 < 600:
            lags.append(round(commits[i] - s / 1000, 1))
    return dict(dist(lags), clock="committer time minus observed_at; excludes the push itself")


def candidate(rows, slots: dict) -> dict:
    """The shadow path on the same opportunities. rows: the baseline table; slots: {decision_ms: slot record}. A slot nobody
    recorded is missed and counts against the candidate."""
    out = []
    for r in rows:
        s = slots.get(r["decision_ms"])
        out.append({"decision_utc": r["decision_utc"], "baseline_eligible": r["eligible"], "candidate_state": "missed: no run recorded" if s is None else s["capture_state"],
                    "candidate_eligible": bool(s and s["eligible"] and s["available_s_before"] is not None), "ages_s": None if s is None else s["ages_s"],
                    "available_s_before": None if s is None else s["available_s_before"], "reasons": [] if s is None else s["reasons"],
                    "published_s_after": None if s is None else (s.get("baseline") or {}).get("published_s_after")})
    n = len(out)
    good = sum(x["candidate_eligible"] for x in out)
    p = pause([x["candidate_eligible"] for x in out])
    basis = sorted({s["availability_basis"] for s in slots.values()})
    durable = basis == ["first verified read-back from the shadow branch"]
    ready = n >= 168 and durable and not p["would_pause"] and p["windows"] > 0
    why = [] if ready else ([f"{n} of 168 scheduled hours"] if n < 168 else []) + ([] if durable else ["availability is not a verified read-back"]) + (
        [f"{p['windows_over_20pct']} rolling 24 h windows above 20%"] if p["would_pause"] else [])
    return {"scheduled": n, "baseline_eligible": sum(x["baseline_eligible"] for x in out), "candidate_eligible": good,
            "candidate_missed": sum(x["candidate_state"].startswith("missed") for x in out), "pause_rule": p,
            "age_s": {k: dist([(x["ages_s"] or {}).get(k) for x in out]) for k in ("ret_1h_bp", "flow_per_depth", "d_oi_1h_pct")},
            "available_s_before": dist([x["available_s_before"] for x in out]), "published_s_after": dist([x["published_s_after"] for x in out]),
            "availability_basis": basis, "verdict": "ready for a registration review" if ready else "not ready: " + "; ".join(why), "slots": out}


def load_slots(folder) -> dict:
    out = {}
    for p in sorted(Path(folder).rglob("slots/**/*.json")):
        d = json.loads(p.read_text())
        out[d["decision_ms"]] = d
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--end", required=True)
    ap.add_argument("--hours", type=int, default=168)
    ap.add_argument("--out")
    ap.add_argument("--slots", help="a checkout of the shadow branch, or a rehearsal folder")
    ap.add_argument("--drift-from")
    a = ap.parse_args(argv)
    end = int(E.instant(a.end).timestamp() * 1000) // HOUR * HOUR
    start = end - a.hours * HOUR
    store = Store(ROOT, cutoff=end + HOUR)
    rows = table(store, start, end)
    doc = {"window_utc": [E.iso(E.epoch_ms(start)), E.iso(E.epoch_ms(end))], "summary": summary(rows), "clocks": clocks(store, start, end), "commit_lag_s": commit_lag(ROOT)}
    if a.drift_from:
        doc["drift"] = drift(store, int(E.instant(a.drift_from).timestamp() * 1000), end)
    if a.slots:
        doc["candidate"] = candidate(rows, load_slots(a.slots))
    if a.out:
        o = Path(a.out)
        o.mkdir(parents=True, exist_ok=True)
        (o / "decisions.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        (o / "summary.json").write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    print(json.dumps(doc, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
