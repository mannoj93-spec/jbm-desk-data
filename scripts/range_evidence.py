#!/usr/bin/env python3
"""range_evidence - RC1D against persistence, recomputed from the score ledger (range-evidence-1.0.0, repo 2.33.0). Read-only.

Three readings of one record, labelled as what they are:
  all windows     the registered comparison: every eligible scored window
  by month        the same, split by decision month (descriptive)
  disjoint        the largest set of windows that do not overlap, chosen by earliest finish. EXPLORATORY: chosen after the fact, and
                  windows that do not overlap are still dependent, because volatility clusters. It is a sensitivity, not a test.
The comparison has been looked at many times since October (weekly report, status file, this script): no single reading of it
is a fresh test. The number is accuracy about the SIZE of a move. It is not a direction, a probability, a trade or a size.
"""
import argparse
import collections
import datetime as dt
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "range-evidence-1.0.0"


def load(lines, horizon):
    out = {}
    for ln in lines:
        if not ln.strip():
            continue
        r = json.loads(ln)
        i = str(r.get("id", ""))
        if not i.startswith(f"range-rc1d-{horizon}-") or i in out or not (r.get("publication") or {}).get("eligible") or r.get("status") not in (None, "scored"):
            continue
        ev = {str(e.get("name", ""))[:2]: e for e in r.get("events") or []}
        if "B2" in ev and "B0" in ev:
            d = dt.datetime.strptime(i.rsplit("-", 1)[1], "%Y%m%dT%H%MZ").replace(tzinfo=dt.timezone.utc)
            out[i] = {"d": d, "start": r.get("start_utc") or r.get("start"), "end": r.get("horizon_utc") or r.get("end"), "b2": ev["B2"]["abs_error_log_lr"], "b0": ev["B0"]["abs_error_log_lr"]}
    return sorted(out.values(), key=lambda x: x["d"])


def windows(rows, manifest_dir, horizon):
    """Actual [start, end) from the frozen forecasts where the score row does not carry them."""
    man = json.loads((manifest_dir / "state/forecast_manifest.json").read_text())
    for r in rows:
        if r["start"] and r["end"]:
            continue
        e = man[f"range-rc1d-{horizon}-{r['d']:%Y%m%dT%H%MZ}"]
        doc = json.loads((manifest_dir / e["frozen"]).read_text())
        r["start"], r["end"] = doc["start_utc"], doc["horizon_utc"]
    return rows


def disjoint(rows):
    out, end = [], ""
    for r in sorted(rows, key=lambda r: (r["end"], r["start"])):
        if r["start"] >= end:
            out.append(r)
            end = r["end"]
    return out


def compare(rows, block=42, draws=2000, seed=7):
    n = len(rows)
    if not n:
        return {"n": 0}
    a, b = sum(r["b2"] for r in rows) / n, sum(r["b0"] for r in rows) / n
    d = [r["b2"] - r["b0"] for r in rows]
    out = {"n": n, "mae_b2": round(a, 5), "mae_b0": round(b, 5), "lower_error_pct": round(100 * (1 - a / b), 2), "better": sum(x < 0 for x in d)}
    if n >= 10 * block:
        rng, k = random.Random(seed), -(-n // block)
        xs = sorted(sum(sum(d[s:s + block]) for s in (rng.randrange(n - block + 1) for _ in range(k))) / (k * block) for _ in range(draws))
        out["diff_mean"], out["ci95_blocks_of_42"] = round(sum(d) / n, 5), [round(xs[int(.025 * draws)], 5), round(xs[int(.975 * draws) - 1], 5)]
    return out


def build(lines, base, horizon="4h"):
    rows = windows(load(lines, horizon), Path(base), horizon)
    by = collections.OrderedDict()
    for r in rows:
        by.setdefault(f"{r['d']:%Y-%m}", []).append(r)
    dj = disjoint(rows)
    return {"version": VERSION, "horizon": horizon, "last_decision_utc": rows[-1]["d"].strftime("%Y-%m-%dT%H:%MZ") if rows else None, "all": compare(rows),
            "by_month": {m: compare(v) for m, v in by.items()}, "disjoint_exploratory": compare(dj),
            "github_evidence_class": "descriptive (reports/range.md): it reports the interval and assigns no support status",
            "desk_reading": "prospectively supported at 4h against persistence, forecast size only (package baserates.md R3): the package's own written criteria, applied to the same rows"}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--horizon", default="4h", choices=("4h", "24h", "72h"))
    ap.add_argument("--scores", help="a scores.jsonl from another commit (default: this checkout's)")
    a = ap.parse_args()
    p = Path(a.scores) if a.scores else ROOT / "registry/scores.jsonl"
    print(json.dumps(build(p.read_text().splitlines(), ROOT, a.horizon), indent=1))
    sys.exit(0)
