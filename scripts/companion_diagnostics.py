#!/usr/bin/env python3
"""companion_diagnostics - why B1 companions are late, what placing them in the range job would have done, and
whether the missed decisions differ from the paired ones (companion-diagnostics-1.0.0, repo 2.33.0). Read-only.

Denominators, one per question:
  attempted   every 4H decision the B1 job looked at (its own ledger, streams/rc1d-b1/attempts.jsonl)
  confirmed   every decision whose RC1D forecast was confirmed before its window: the ones B1 could be paired with
  paired      B1 registered and confirmed in time as well

Timing replay: B1's code is unchanged and takes about a second; it would start once RC1D's confirmation is persisted.
Start-up (START_S) and push-and-read-back (PUSH_S) are taken above the longest persist and push steps seen in the three
traced runs. The replay is an expectation about timing only; realized on-time results start after the merge.

Selection: decisions with and without a pair are compared on what was known before the decision - the persistence range
B0 (the size of the trailing range), a scheduled release inside the window, and the hour. The comparison is descriptive.
"""
import argparse
import collections
import datetime as dt
import gzip
import hashlib
import json
import math
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "companion-diagnostics-1.0.0"
START_S, PUSH_S, MARGIN_S = 10, 20, 120


def rows(p):
    p = Path(p)
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.is_file() else []


def ms(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000


def q(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))] if xs else None


def ledger(base, end=None):
    """{decision: final 4h state}: frozen if B1 was ever registered, else the code that closed it."""
    by = collections.defaultdict(list)
    for r in rows(base / "streams/rc1d-b1/attempts.jsonl"):
        if r["id"].startswith("rc1d-b1-4h-") and (end is None or r["decision_utc"] < end):
            by[r["decision_utc"]].append(r)
    return {d: ("frozen" if any(r["state"] == "frozen" for r in rs) else rs[-1]["code"], rs) for d, rs in by.items()}


def confirmed(base, end=None):
    out = {}
    for r in rows(base / "state/range_publications.jsonl"):
        d = r["attempt"].split("#")[0]
        if r["eligible"] and (end is None or d < end):
            out.setdefault(d, r)
    return out


def replay(pub):
    """(would freeze in time, would be confirmed before the window) for one confirmed RC1D publication."""
    freeze = pub["confirmed"] / 1000 + START_S
    start = pub["start_ms"] / 1000
    return start - freeze >= MARGIN_S and freeze + PUSH_S < start


def features(base, decision, manifest):
    entry = manifest.get(f"range-rc1d-4h-{decision[:10].replace('-', '')}T{decision[11:13]}00Z") or {}
    p = base / str(entry.get("frozen"))
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != entry.get("sha256"):
        return None
    doc = json.loads(p.read_text())
    b0 = next((e["point"] for e in doc["events"] if e["name"].startswith("B0")), None)
    bundle = base / f"desk/inputs/{decision[:7]}/{doc['input_bundle']}.json.gz"
    ev = None
    if bundle.is_file():
        f = json.loads(gzip.decompress(bundle.read_bytes()))["features"]["4h"]
        ev = f.get("releases")
    return {"b0": b0, "event": ev, "hour": int(decision[11:13])}


def selection(base, paired, missed):
    out, manifest = {}, json.loads((base / "state/forecast_manifest.json").read_text())
    for name, ds in (("paired", paired), ("missed", missed)):
        fs = [f for f in (features(base, d, manifest) for d in ds) if f and f["b0"]]
        lb = [math.log(f["b0"]) for f in fs]
        out[name] = {"n": len(ds), "described": len(fs), "b0_range_pct_median": round(100 * math.exp(st.median(lb)), 3) if lb else None,
                     "log_b0_mean": round(st.mean(lb), 4) if lb else None, "log_b0_sd": round(st.stdev(lb), 4) if len(lb) > 1 else None,
                     "with_release_in_window": sum(1 for f in fs if f["event"]), "by_hour_utc": dict(sorted(collections.Counter(f["hour"] for f in fs).items()))}
    a, b = out["paired"], out["missed"]
    if a["log_b0_sd"] and b["log_b0_sd"]:
        sd = math.sqrt((a["log_b0_sd"] ** 2 + b["log_b0_sd"] ** 2) / 2)
        out["standardized_difference_log_b0"] = round((a["log_b0_mean"] - b["log_b0_mean"]) / sd, 3)
    return out


def build(base, end=None):
    led, pub = ledger(base, end), confirmed(base, end)
    first = min(led)
    pub = {d: p for d, p in pub.items() if d >= first}
    months = {}
    for d, (s, _) in led.items():
        m = months.setdefault(d[:7], {"attempted": 0, "confirmed": 0, "registered": 0, "late": 0, "rc1d_unavailable": 0, "replay_in_time": 0})
        m["attempted"] += 1
        m[{"frozen": "registered", "late": "late"}.get(s, "rc1d_unavailable")] += 1
    for d, p in pub.items():
        m = months.setdefault(d[:7], collections.Counter())
        m["confirmed"] += 1
        m["replay_in_time"] += replay(p)
    late = [r for d, (s, rs) in led.items() if s == "late" for r in rs if r.get("code") == "late"][-10_000:]
    lat = [(r["t_ms"] - r["start_ms"]) / 1000 for r in late]
    head = [(p["start_ms"] - p["confirmed"]) / 1000 for p in pub.values()]
    early = [d for d, (s, _) in led.items() if s == "rc1d-unavailable" and d in pub]
    paired = sorted(d for d in pub if led.get(d, ("",))[0] == "frozen")
    missed = sorted(d for d in pub if d not in set(paired))
    recent = sorted(pub)[-42:]
    return {"version": VERSION, "through": max(led), "months": months,
            "rolling_42": {"confirmed": len(recent), "registered": sum(d in set(paired) for d in recent)},
            "late": {"n": len(lat), "after_window_opened": sum(x >= 0 for x in lat), "median_s_after_open": round(st.median(lat), 1) if lat else None,
                     "p90_s": round(q(lat, .9), 1) if lat else None, "max_s": round(max(lat), 1) if lat else None},
            "closed_before_rc1d_existed": {"n": len(early), "decisions": sorted(early)},
            "primary_headroom_s": {"n": len(head), "min": round(min(head), 1), "p5": round(q(head, .05), 1), "median": round(st.median(head), 1)},
            "replay": {"assumptions": {"start_s": START_S, "push_s": PUSH_S, "margin_s": MARGIN_S}, "in_time": sum(replay(p) for p in pub.values()), "of": len(pub)},
            "selection": selection(base, paired, missed),
            "selection_since_nov7": selection(base, [d for d in paired if d >= "2026-11-07"], [d for d in missed if d >= "2026-11-07"])}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--end", help="only decisions before this ISO instant")
    print(json.dumps(build(ROOT, ap.parse_args().end), indent=1, sort_keys=True))
    sys.exit(0)
