"""desk_calendar - one versioned consumer of the scheduled-release calendar (calendar-1.0.0, package 12.4.27; Nov 29
review D2). Byte-identical copy in the repository at research_tools/release_calendar.py (the shadow consumer).

Why. A calendar stripped of every event passed the package loader and could answer "no print": coverage was read
from a header line, never checked against the events, so an empty interval looked verified. And a window past the
end of one family's schedule (FOMC ends Dec 9 2026 in the frozen file) was answered from the families that were
still covered. This module keeps four different answers apart:

  verified-empty    every in-scope family covers the whole window, passed its cadence check, is fresh, and has no
                    scheduled event in the window
  events            at least one scheduled event in the window (a fact, whatever the other families say)
  unknown           some family does not cover the window (missing schedule), is stale (expired overlay), was
                    retrieved after the cutoff (future-retrieved), or failed validation (invalid)
  excluded          families this calendar does not carry by design (BEA: GDP, PCE) - named, never silently empty

Each family carries its own coverage, retrieval and effective times, source, and events with a status (scheduled,
cancelled, superseded); only scheduled events count, and cancelled or superseded dates stay in the record. A family
whose coverage holds a month (CPI, NFP, PPI) or a 70-day stretch (FOMC) with no scheduled event is invalid - that is
the check a stripped calendar fails. The content hash of the exact bytes read is recorded; a frozen calendar is
accepted only when its hash equals the expected (release-identity) hash, so a replay resolves by the original hash.

Formats read: the frozen CSV (`# ... Coverage: CPI/NFP/PPI Feb 2020 - Dec 15 2026; FOMC Jan 2020 - Dec 9 2026`), the
12.4.26 current-calendar JSON (one coverage for all families), and schema `release-calendar/2` (per family). Pure
functions; no clock; stdlib only.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import re

VERSION = "calendar-1.0.0"
UTC = dt.timezone.utc
FAMILIES = ("CPI", "NFP", "PPI", "FOMC")
EXCLUDED = {"BEA": "GDP and PCE (BEA) are not carried by this calendar: check by search (queue O45)"}
MONTHLY = ("CPI", "NFP", "PPI")
FOMC_MAX_GAP = dt.timedelta(days=70)
MAX_AGE = dt.timedelta(days=35)
STATUSES = ("scheduled", "cancelled", "superseded")
# Months (or FOMC stretches) with no scheduled release that history explains. Each is named with its cause; anything
# else without a release fails the cadence check. The frozen CSV records releases that happened, not cancellations.
DOCUMENTED_GAPS = {
    ("CPI", "2025-11"): "Oct-Nov 2025 federal shutdown: no CPI release in November 2025",
    ("NFP", "2025-10"): "Oct-Nov 2025 federal shutdown: no Employment Situation release in October 2025",
    ("PPI", "2025-10"): "Oct-Nov 2025 federal shutdown: no PPI release in October 2025",
    ("PPI", "2025-12"): "shutdown backlog: no PPI release in December 2025, two in January 2026 (cause inferred "
                        "from the backlog; not independently verified here)",
    ("FOMC", "2020-03"): "the Mar 17-18 2020 meeting was cancelled (unscheduled cuts Mar 3 and Mar 15; the frozen "
                         "file's own method note)",
}


def _t(x) -> dt.datetime | None:
    if isinstance(x, dt.datetime):
        return x.astimezone(UTC) if x.tzinfo else None
    if not isinstance(x, str) or not x.strip():
        return None
    try:
        t = dt.datetime.fromisoformat(x.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return t.astimezone(UTC) if t.tzinfo else None


def iso(t) -> str | None:
    return None if t is None else t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _family(name: str) -> str | None:
    n = (name or "").strip().upper().split()[0] if (name or "").strip() else ""
    return n if n in FAMILIES else None


def _end_of_day(mon: str, day: str, yr: str) -> dt.datetime:
    d = dt.datetime.strptime(f"{mon} {day} {yr}", "%b %d %Y").replace(tzinfo=UTC)
    return d + dt.timedelta(days=1) - dt.timedelta(seconds=1)


def _start_of_month(mon: str, yr: str) -> dt.datetime:
    return dt.datetime.strptime(f"{mon} 1 {yr}", "%b %d %Y").replace(tzinfo=UTC)


# ------------------------------------------------------------------------------------------------- parsing
def parse(raw: bytes, *, kind: str | None = None) -> dict:
    """{families: {F: {coverage, events, retrieved_utc, effective_utc, source}}, sha256, kind, problems}. Never
    raises on content: a malformed file returns problems and no families."""
    sha = hashlib.sha256(raw or b"").hexdigest()
    out = {"sha256": sha, "families": {}, "problems": [], "kind": kind, "version": VERSION}
    text = (raw or b"").decode("utf-8", errors="replace")
    k = kind or ("json" if text.lstrip().startswith("{") else "csv")
    out["kind"] = k
    if k == "csv":
        head = "".join(line for line in text.splitlines(True) if line.startswith("#"))
        m = re.search(r"Coverage:([^\n]*)", head)
        cov = {}
        if m:
            for fams, m0, y0, mon, day, yr in re.findall(
                    r"([A-Z/]+)\s+([A-Z][a-z]{2})\s+(\d{4})\s*-\s*([A-Z][a-z]{2})\s+(\d{1,2})\s+(\d{4})", m.group(1)):
                for f in fams.split("/"):
                    if f in FAMILIES:
                        cov[f] = (_start_of_month(m0, y0), _end_of_day(mon, day, yr))
        rows = list(csv.DictReader(io.StringIO("".join(line for line in text.splitlines(True) if not line.startswith("#")))))
        built = re.search(r"Built ([A-Z][a-z]{2}) (\d{1,2})(?:-\d{1,2})? (\d{4})", head)
        retrieved = _end_of_day(*built.groups()) if built else None
        for f in FAMILIES:
            if f not in cov:
                continue
            evs = []
            for r in rows:
                if _family(r.get("event")) == f:
                    t = _t(r.get("release_utc"))
                    if t is None:
                        out["problems"].append(f"{f}: a row without a timezone-aware release_utc")
                        continue
                    evs.append({"release_utc": t, "status": "scheduled"})
            out["families"][f] = {"coverage": cov[f], "events": evs, "retrieved_utc": retrieved, "effective_utc": None,
                                  "source": "frozen CSV header and rows"}
        if not cov:
            out["problems"].append("no Coverage line naming CPI, NFP, PPI or FOMC")
        return out
    try:
        d = json.loads(text)
    except ValueError as exc:
        out["problems"].append(f"not JSON ({type(exc).__name__})")
        return out
    if not isinstance(d, dict):
        out["problems"].append("not a JSON object")
        return out
    if d.get("schema") == "release-calendar/2":
        for f, fd in (d.get("families") or {}).items():
            if f in EXCLUDED or f not in FAMILIES or not isinstance(fd, dict):
                continue
            cs, ce = _t(fd.get("coverage_start_utc")), _t(fd.get("coverage_end_utc"))
            evs, bad = [], []
            for e in fd.get("events") or []:
                t = _t((e or {}).get("release_utc")) if isinstance(e, dict) else None
                st = (e or {}).get("status", "scheduled") if isinstance(e, dict) else None
                if t is None or st not in STATUSES:
                    bad.append(repr(e)[:60])
                    continue
                evs.append({"release_utc": t, "status": st, "supersedes": e.get("supersedes"), "note": e.get("note")})
            if bad:
                out["problems"].append(f"{f}: malformed events {bad[:2]}")
            out["families"][f] = {"coverage": (cs, ce) if cs and ce else None, "events": evs,
                                  "retrieved_utc": _t(fd.get("retrieved_utc")), "effective_utc": _t(fd.get("effective_utc")),
                                  "source": fd.get("source")}
        return out
    cs, ce = _t(d.get("coverage_start_utc")), _t(d.get("coverage_end_utc"))
    rt = _t(d.get("retrieved_utc"))
    for f in FAMILIES:
        evs = []
        for e in d.get("events") or []:
            if isinstance(e, dict) and _family(e.get("event")) == f:
                t = _t(e.get("release_utc"))
                if t is None:
                    out["problems"].append(f"{f}: an event without a timezone-aware release_utc")
                    continue
                evs.append({"release_utc": t, "status": e.get("status", "scheduled")})
        out["families"][f] = {"coverage": (cs, ce) if cs and ce else None, "events": evs, "retrieved_utc": rt,
                              "effective_utc": None, "source": d.get("source")}
    return out


# ---------------------------------------------------------------------------------------------- validation
def _months(a: dt.datetime, b: dt.datetime):
    """Calendar months that lie wholly inside [a, b]."""
    y, m = a.year, a.month
    first = dt.datetime(y, m, 1, tzinfo=UTC)
    if first < a:
        m += 1
        if m == 13:
            y, m = y + 1, 1
    while True:
        s = dt.datetime(y, m, 1, tzinfo=UTC)
        nm = (y + (m == 12), 1 if m == 12 else m + 1)
        e = dt.datetime(nm[0], nm[1], 1, tzinfo=UTC) - dt.timedelta(seconds=1)
        if e > b:
            return
        yield s, e
        y, m = nm


def validate_family(f: str, fd: dict) -> list[str]:
    """Problems with one family: coverage present and ordered, events inside coverage, and the cadence check -
    a monthly family needs a scheduled event in every whole month of its coverage; FOMC needs one at least every 70
    days. An empty or stripped family fails."""
    p = []
    cov = fd.get("coverage")
    if not cov or cov[0] is None or cov[1] is None or cov[1] <= cov[0]:
        return [f"{f}: no valid coverage"]
    a, b = cov
    sched = sorted(e["release_utc"] for e in fd.get("events", []) if e.get("status") == "scheduled")
    if any(not a <= t <= b for t in sched):
        p.append(f"{f}: a scheduled event outside its own coverage")
    if not sched:
        return p + [f"{f}: no scheduled event in coverage {iso(a)} - {iso(b)} (a stripped or empty schedule)"]
    if f in MONTHLY:
        for s, e in _months(a, b):
            if not any(s <= t <= e for t in sched) and (f, f"{s:%Y-%m}") not in DOCUMENTED_GAPS:
                p.append(f"{f}: no scheduled event in {s:%b %Y}")
    else:
        pts = [a] + sched + [b]
        for x, y in zip(pts, pts[1:]):
            gap_months = {f"{x + dt.timedelta(days=d):%Y-%m}" for d in range(1, max(1, (y - x).days))}
            if y - x > FOMC_MAX_GAP and not any(("FOMC", m) in DOCUMENTED_GAPS for m in gap_months):
                p.append(f"FOMC: {(y - x).days} days without a scheduled meeting ({iso(x)} - {iso(y)})")
    return p


def load(raw: bytes, now, *, kind: str | None = None, expected_sha256: str | None = None,
         max_age: dt.timedelta = MAX_AGE, frozen: bool = False) -> dict:
    """Parse and validate a calendar as of the cutoff `now`. Per family: state ok | stale | future-retrieved |
    invalid, with its reason. A frozen calendar (frozen=True) is valid only with the expected hash; it does not go
    stale (its coverage end is what limits it), but a file retrieved after the cutoff is still refused."""
    n = _t(now)
    c = parse(raw, kind=kind)
    c["as_of_utc"] = iso(n)
    c["frozen"] = frozen
    if expected_sha256 is not None and c["sha256"] != expected_sha256:
        c["problems"].append(f"content sha256 {c['sha256'][:12]} is not the expected {expected_sha256[:12]}")
        c["hash_ok"] = False
    else:
        c["hash_ok"] = expected_sha256 is not None or not frozen
    for f, fd in c["families"].items():
        probs = validate_family(f, fd)
        rt = fd.get("retrieved_utc")
        if not c["hash_ok"]:
            fd.update(state="invalid", reason="; ".join(c["problems"][-1:]))
        elif probs:
            fd.update(state="invalid", reason="; ".join(probs[:2]))
        elif rt is not None and n is not None and rt > n:
            fd.update(state="future-retrieved", reason=f"retrieved {iso(rt)}, after the cutoff {iso(n)}")
        elif not frozen and (rt is None or (n - rt) > max_age):
            fd.update(state="stale", reason=f"retrieved {iso(rt)}; older than {max_age.days} days at {iso(n)} (expired overlay)"
                      if rt else "no retrieval time")
        else:
            fd.update(state="ok", reason="ok")
    return c


def merge(*cals: dict) -> dict:
    """Per family, the usable calendars (state ok) in order; coverage is the union only where they touch or
    overlap. Scheduled events are the union; a later calendar's cancelled / superseded entry removes the same
    instant from the schedule (revisions are kept as records)."""
    fams = {}
    for c in cals:
        for f, fd in (c or {}).get("families", {}).items():
            if fd.get("state") != "ok":
                fams.setdefault(f, {"segments": [], "events": {}, "records": [], "rejected": []})["rejected"].append(
                    {"sha256": c["sha256"][:12], "state": fd.get("state"), "reason": fd.get("reason")})
                continue
            g = fams.setdefault(f, {"segments": [], "events": {}, "records": [], "rejected": []})
            g["segments"].append(fd["coverage"])
            for e in fd["events"]:
                g["records"].append({"release_utc": iso(e["release_utc"]), "status": e["status"], "from": c["sha256"][:12]})
                if e["status"] == "scheduled":
                    g["events"][e["release_utc"]] = e
                else:
                    g["events"].pop(e["release_utc"], None)
    for g in fams.values():
        segs = sorted(g["segments"])
        merged = []
        for a, b in segs:
            if merged and a <= merged[-1][1] + dt.timedelta(seconds=1):
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        g["coverage"] = merged
        g["scheduled"] = sorted(g["events"])
    return {"families": fams, "sources": [c["sha256"] for c in cals if c], "version": VERSION}


def window(merged: dict, start, end, families=FAMILIES) -> dict:
    """The answer for [start, end): per family 'events' | 'verified-empty' | 'missing-schedule' (no usable coverage
    of the whole window; the rejected calendars' reasons are attached), the overall state, and the excluded families.
    Overall: 'events' if any family has a scheduled event in the window; else 'verified-empty' only if every family
    verified the whole window; else 'unknown'."""
    a, b = _t(start), _t(end)
    per, any_ev, all_ok = {}, False, True
    for f in families:
        g = merged["families"].get(f)
        if g is None:
            per[f] = {"state": "missing-schedule", "reason": "no calendar carries this family"}
            all_ok = False
            continue
        evs = [t for t in g["scheduled"] if a <= t < b]
        covered = any(x <= a and b <= y + dt.timedelta(seconds=1) for x, y in g["coverage"])
        if evs:
            per[f] = {"state": "events", "events": [iso(t) for t in evs], "covered": covered}
            any_ev = True
        elif covered:
            per[f] = {"state": "verified-empty"}
        else:
            ends = [iso(y) for _, y in g["coverage"]]
            per[f] = {"state": "missing-schedule", "coverage_ends": ends, "rejected": g["rejected"]}
            all_ok = False
    state = "events" if any_ev else ("verified-empty" if all_ok else "unknown")
    return {"state": state, "families": per, "excluded": dict(EXCLUDED), "start_utc": iso(a), "end_utc": iso(b),
            "version": VERSION}
