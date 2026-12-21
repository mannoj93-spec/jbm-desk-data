"""Post-cutover check for the Binance 5-minute series (repo 2.31.0; the switch itself is 2.30.11, PR #67).

From 2026-12-01T00:00:00Z (Nov 30 2026, 7:00 PM New York) rows of the five Binance 5-minute series are written to
daily files (data/series/<name>/YYYY-MM-DD.jsonl); rows stamped before that stay in the monthly file. This script
reads the files as they are and reports, per series:

  structure   no monthly file holds a row at or after the cutover; every daily file holds only its own day's rows;
              no daily file is named before the cutover; no (t, sym) key appears twice across files (a repeat with
              different content is a conflict)
  boundary    the last monthly row and the first daily row, with their availability (max(observed_at,
              schema.known_time)) - the clock the studies use, which partitioning must not change
  reader      lab.data.Store - the reader every study uses - returns each stamp in the window once, and the same
              stamps the files hold
  gaps        missing 5-minute stamps on the grid in the window, up to the newest stamp that should be published
              (reported, not a failure: a gap is a collection fact to surface, not a partition defect)

States: pending (before the first daily row is due), ok, gaps (structure ok, stamps missing), missing-daily (the
cutover has passed by more than 45 minutes and no daily file exists), failed (a structural rule broken). Exit code
1 for missing-daily or failed, else 0. Read-only; it writes nothing.

    python scripts/check_series_cutover.py                    # now, the repository this file is in
    python scripts/check_series_cutover.py --now 2026-12-01T01:00:00Z --base /path/to/checkout
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import schema  # noqa: E402
import storage  # noqa: E402

VERSION = "series-cutover-check-1.0.1"
CUT = schema.ms("2026-12-01T00:00:00Z")
M5 = 5 * schema.MINUTE
NAMES = tuple(f"binance_{ep}_5m" for ep in ("globalLongShortAccountRatio", "topLongShortAccountRatio",
                                            "topLongShortPositionRatio", "openInterestHist", "takerlongshortRatio"))
DAILY = re.compile(r"^(\d{4}-\d{2}-\d{2})\.jsonl$")
MONTHLY = re.compile(r"^(\d{4}-\d{2})\.jsonl$")
FIRST_DAILY_DUE_MIN = 45        # first daily row is stamped 00:00Z, published ~5 min later, collected every 15 min


def iso(ms):
    return None if ms is None else dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _day(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d")


def _month(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m")


def inspect(base, name, now_ms, window_h=2):
    """One series. Returns a dict with state and the evidence behind it."""
    from lab.data import Store
    folder = Path(base) / "data" / "series" / name
    out = {"series": name, "problems": [], "files": []}
    by_key, conflicts, structural = {}, [], []
    monthly_last, daily_first = None, None
    for p in sorted(folder.glob("*.jsonl")):
        rows = storage.read_rows(p)
        out["files"].append({"name": p.name, "rows": len(rows)})
        m, d = MONTHLY.match(p.name), DAILY.match(p.name)
        if not (m or d):
            structural.append(f"{p.name}: neither a monthly nor a daily file name")
            continue
        for r in rows:
            t = r.get("t")
            if not isinstance(t, int):
                structural.append(f"{p.name}: a row without an integer t")
                continue
            if m and (t >= CUT or _month(t) != m.group(1)):
                structural.append(f"{p.name}: row {iso(t)} belongs in "
                                  f"{_day(t) + '.jsonl' if t >= CUT else _month(t) + '.jsonl'}")
            if d and (t < CUT or _day(t) != d.group(1)):
                structural.append(f"{p.name}: row {iso(t)} is not this day's after the cutover")
            k = (t, r.get("sym"))
            if k in by_key:
                same = by_key[k].get("f") == r.get("f") and by_key[k].get("r") == r.get("r")
                (structural if not same else conflicts).append(
                    f"{iso(t)} appears twice ({'different content' if not same else 'identical content'})")
            else:
                by_key[k] = r
            if t < CUT and (monthly_last is None or t > monthly_last["t"]):
                monthly_last = r
            if t >= CUT and (daily_first is None or t < daily_first["t"]):
                daily_first = r
        if d and d.group(1) < _day(CUT):
            structural.append(f"{p.name}: a daily file before the cutover")
    out["duplicates_identical"] = conflicts

    def boundary(r):
        if r is None:
            return None
        avail = max(r["observed_at"], schema.known_time(name, r["t"])) if r.get("observed_at") is not None else None
        return {"t_utc": iso(r["t"]), "observed_utc": iso(r.get("observed_at")), "available_utc": iso(avail)}
    out["last_monthly_row"], out["first_daily_row"] = boundary(monthly_last), boundary(daily_first)

    lo, hi = CUT - window_h * schema.H, CUT + window_h * schema.H
    # the window is [lo, hi): 1.0.0 also asked for the stamp AT hi and so reported a gap on complete data (Dec 21 2026)
    published_through = min(hi - M5, now_ms - 2 * M5)                  # stamps newer than this may not exist yet
    stamps = sorted(t for (t, _s) in by_key if lo <= t < hi)
    grid = set(range(lo, published_through - published_through % M5 + 1, M5)) if published_through >= lo else set()
    out["gaps_utc"] = [iso(t) for t in sorted(grid - set(stamps))]
    store = Store(base, cutoff=now_ms + 10 * schema.H)
    seen = [r["t"] for r in store.series(name) if lo <= r["t"] < hi]
    if len(seen) != len(set(seen)):
        structural.append("the study reader returned a stamp more than once")
    if sorted(set(seen)) != stamps:
        structural.append("the study reader's stamps differ from the files'")
    out["reader_rows_in_window"] = len(seen)
    out["window_utc"] = [iso(lo), iso(hi)]
    out["problems"] = structural
    if structural:
        out["state"] = "failed"
    elif now_ms < CUT + FIRST_DAILY_DUE_MIN * schema.MINUTE:
        out["state"] = "pending"
    elif daily_first is None:
        out["state"] = "missing-daily"
    elif out["gaps_utc"]:
        out["state"] = "gaps"
    else:
        out["state"] = "ok"
    return out


def run(base, now_ms):
    res = [inspect(base, n, now_ms) for n in NAMES]
    order = ("failed", "missing-daily", "gaps", "pending", "ok")
    worst = min((r["state"] for r in res), key=order.index)
    return {"version": VERSION, "checked_utc": iso(now_ms), "cutover_utc": iso(CUT), "state": worst, "series": res}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=str(ROOT))
    ap.add_argument("--now", default=None, help="UTC instant (YYYY-MM-DDTHH:MM:SSZ); default the clock")
    a = ap.parse_args(argv)
    now_ms = schema.ms(a.now) if a.now else int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000)
    out = run(a.base, now_ms)
    print(json.dumps(out, indent=1))
    return 1 if out["state"] in ("failed", "missing-daily") else 0


if __name__ == "__main__":
    sys.exit(main())
