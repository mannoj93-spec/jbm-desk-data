#!/usr/bin/env python3
"""calendar_shadow - an independently versioned calendar consumer run in SHADOW beside the range job (repo 2.31.0;
Nov 29 2026 review D2). Read-only: it never changes a forecast, a feature, the frozen calendar or the range job.

Who uses which calendar today:
  skill (package)  desk_pull.print_within_24h / operative - the frozen CSV at its release-identity hash, plus the
                   dated current calendar while fresh (package 12.4.27, desk_calendar)
  range job        desk/range_job.py - the frozen CSV only (desk/releases_2020_2026.csv, sha f7f1fd69...): release
                   terms enter the B2 features of every horizon (4h, 24h, 72h) through range_contract.decision_row,
                   and a window past the last event is annotated "later releases unknown" while its terms read as no
                   release
  market studies   the frozen CSV bytes are inside their frozen identity (unchanged here)

What this does. For every registered RC1D forecast, at the forecast's own decision time (the identical cutoff), it
asks research_tools/release_calendar (byte-identical to the package's desk_calendar) about the same window, with
the frozen CSV accepted only at its release hash and the dated current calendar (calendars/current_calendar.json)
admitted only if it was retrieved by that cutoff - no retrospective substitution. It reports agreement and the
windows where the job's answer was blind (shadow 'unknown'). It also lists the coming decisions whose windows cross
a frozen family's coverage end and what the shadow would answer with the current overlay.

Adoption changes a registered feature (release terms of B2), so it is a prospective successor contract, not a fix:
docs/proposals/2026-11-30-calendar-successor.md. Until then the job keeps its frozen calendar and this runs beside it.

    python scripts/calendar_shadow.py [--since 2026-11-01] [--ahead-days 21] [--now ISO]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "desk")]

from research_tools import release_calendar as K  # noqa: E402

VERSION = "calendar-shadow-1.0.0"
FROZEN = ROOT / "desk/releases_2020_2026.csv"
CURRENT = ROOT / "calendars/current_calendar.json"
UTC = dt.timezone.utc
HOURS = {"4h": 4, "24h": 24, "72h": 72}
WINDOW_OFFSET = dt.timedelta(minutes=25)           # RC1D: the window opens 25 minutes after the decision


def _t(x):
    return dt.datetime.fromisoformat(x.replace("Z", "+00:00")).astimezone(UTC)


def calendars_at(cutoff):
    exp = json.loads((ROOT / "desk/release.json").read_text())["calendar"]["sha256"]
    cals = [K.load(FROZEN.read_bytes(), cutoff, expected_sha256=exp, frozen=True)]
    if CURRENT.exists():
        cals.append(K.load(CURRENT.read_bytes(), cutoff))
    return K.merge(*cals), cals


def job_events(regime: str) -> list:
    return sorted(re.findall(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", regime.split(";")[0])) \
        if regime.startswith("releases inside the window") else []


def compare(since=None) -> dict:
    manifest = json.loads((ROOT / "state/forecast_manifest.json").read_text())
    rows, counts = [], {"agree": 0, "job_blind": 0, "disagree": 0}
    for fid in sorted(manifest):
        e = manifest[fid]
        try:
            doc = json.loads((ROOT / e["frozen"]).read_text())
        except (OSError, ValueError, KeyError):
            continue
        d = _t(doc["decision_utc"])
        if since and d < since:
            continue
        m, _ = calendars_at(d)
        w = K.window(m, _t(doc["start_utc"]), _t(doc["horizon_utc"]))
        shadow = sorted(t for v in w["families"].values() for t in v.get("events", []))
        job = job_events(doc.get("event_regime", ""))
        if w["state"] == "unknown" and not job:
            kind = "job_blind"
        elif shadow == job and w["state"] in ("events", "verified-empty"):
            kind = "agree"
        else:
            kind = "disagree"
        counts[kind] += 1
        if kind != "agree":
            rows.append({"id": fid, "decision_utc": doc["decision_utc"], "window": [doc["start_utc"], doc["horizon_utc"]],
                         "job": job or "no release (frozen calendar)", "shadow": w["state"],
                         "families": {k: v["state"] for k, v in w["families"].items()}, "kind": kind})
    return {"counts": counts, "differences": rows}


def ahead(now, days) -> list:
    """Coming 4H decisions whose windows cross a frozen family's coverage end, with the shadow's answer at `now`."""
    frozen = K.load(FROZEN.read_bytes(), now, expected_sha256=json.loads((ROOT / "desk/release.json").read_text())
                    ["calendar"]["sha256"], frozen=True)
    ends = {f: v["coverage"][1] for f, v in frozen["families"].items()}
    m, _ = calendars_at(now)
    out, d = [], now.replace(minute=0, second=0, microsecond=0)
    d += dt.timedelta(hours=(4 - d.hour % 4) % 4 or 4)
    while d < now + dt.timedelta(days=days):
        for h, n in HOURS.items():
            a, b = d + WINDOW_OFFSET, d + WINDOW_OFFSET + dt.timedelta(hours=n)
            past = sorted(f for f, e in ends.items() if b > e)
            if past:
                w = K.window(m, a, b)
                job = sorted(K.iso(e["release_utc"]) for f in frozen["families"].values() for e in f["events"]
                             if a <= e["release_utc"] < b)
                shadow = sorted(t for v in w["families"].values() for t in v.get("events", []))
                out.append({"decision_utc": K.iso(d), "horizon": h, "window_end_utc": K.iso(b),
                            "frozen_families_past_coverage": past, "shadow_with_overlay": w["state"],
                            "job_events": job, "shadow_events": shadow, "features_differ": job != shadow})
        d += dt.timedelta(hours=4)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--since", default="2026-11-01T00:00:00Z")
    ap.add_argument("--ahead-days", type=int, default=21)
    ap.add_argument("--now", default=None)
    a = ap.parse_args(argv)
    now = _t(a.now) if a.now else dt.datetime.now(UTC)
    c = compare(_t(a.since))
    fwd = ahead(now, a.ahead_days)
    first = fwd[0] if fwd else None
    first_diff = next((x for x in fwd if x["features_differ"]), None)
    print(json.dumps({"version": VERSION, "consumer": K.VERSION, "checked_utc": K.iso(now), "past": c,
                      "first_blind_window": first, "first_feature_difference": first_diff,
                      "ahead_count": len(fwd), "ahead": fwd[:12]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
