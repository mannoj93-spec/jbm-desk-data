#!/usr/bin/env python3
"""range_rc1e - the RC1E range stream: RC1D's successor for release-calendar coverage (rc1e-1.0.0, repo 2.32.0).

Why. RC1D (desk/range_job.py, desk/range_contract.py) reads one frozen calendar whose coverage ends Dec 9 2026 (FOMC)
and Dec 15 2026 (CPI, NFP, PPI). From the 72h window decided Jan 5 2027 16:00Z its registered release terms say "no
release" where a scheduled release falls inside the window (calendar shadow, docs/proposals/2026-11-30-calendar-
successor.md). Feeding RC1D a different calendar would change what a registered contract computes, and the frozen
calendar's bytes and desk/*.py sit inside the market studies' frozen identity. So RC1D stays exactly as registered and
is scored as registered; RC1E is a new contract with its own registration and its own clock.

What RC1E is. RC1D with one change: release times come from the frozen desk calendar (pinned by hash) merged with the
dated current calendars through research_tools/release_calendar (calendar-1.0.0). A current calendar is admitted at a
decision only if it was retrieved at or before the decision and is no older than 35 days there. And where RC1D
answers "no release" past its coverage, RC1E makes no forecast: a decision whose feature interval is not covered by
every family (CPI, NFP, PPI, FOMC) is recorded as abstained, with the reason. Windows, inputs, model, fit procedure,
point rule, quantiles, baseline and losses are RC1D's, from the same frozen modules, imported and never modified.

Where it lives. Outside desk/ (the studies' identity covers desk/*.py and the frozen calendar). Its records share the
repository registry (ids range-rc1e-<h>-<decision>, registration.register_batch) and the repository scorer, which
applies RC1D's eligibility rule to them (scoring.py). Everything else is its own:
  streams/range-rc1e/registration.json   the contract's registration (spec, accepted module hashes, clock rule)
  streams/range-rc1e/fits/YYYY-MM.json   the monthly fit, built from RC1D's retained history with RC1E's calendar
  streams/range-rc1e/inputs/YYYY-MM/     content-addressed input bundles
  streams/range-rc1e/calendars/          content-addressed copies of every current calendar a bundle names
  state/range_rc1e_attempts.jsonl, state/range_rc1e_publications.jsonl, state/range_rc1e_scoring.jsonl
  reports/range_rc1e_status.json, reports/range_rc1e.md

Commands: refit | forecast | confirm | score | status | replay <id>. Stdlib only.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import os
import sys
import tempfile
import time
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DESK = BASE / "desk"
for _p in (str(DESK), str(BASE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import range_contract as C      # noqa: E402  (frozen; imported, never modified)
import range_job as J           # noqa: E402  (frozen; imported, never modified)
import range_model as R         # noqa: E402  (frozen; imported, never modified)
from research_tools import release_calendar as RCAL   # noqa: E402

VERSION = "rc1e-1.0.0"
CONTRACT = "RC1E"
CONTRACT_VERSION = "contract-rc1e-1.0.0"
ID_PREFIX = "range-rc1e-"
UTC = dt.timezone.utc

FROZEN_CALENDAR = "desk/releases_2020_2026.csv"
FROZEN_CALENDAR_SHA = "f7f1fd69f98d05b0ea5f587327fb31727dff707119ced7a0ad613ca0b2375074"
CURRENT_CALENDAR = "calendars/current_calendar.json"
MAX_AGE = RCAL.MAX_AGE                       # 35 days: an overlay older than this at the decision is not admitted
COVER_FROM = dt.datetime(2026, 12, 1, tzinfo=UTC)   # before this the frozen calendar alone is RC1E's calendar

STREAM = "streams/range-rc1e"
REGISTRATION = f"{STREAM}/registration.json"
FITS, INPUTS, CALENDARS = f"{STREAM}/fits", f"{STREAM}/inputs", f"{STREAM}/calendars"
ATTEMPTS = "state/range_rc1e_attempts.jsonl"
PUBLICATIONS = "state/range_rc1e_publications.jsonl"
SCORING = "state/range_rc1e_scoring.jsonl"
STATUS_JSON, STATUS_MD = "reports/range_rc1e_status.json", "reports/range_rc1e.md"
STATUS = "RC1E prospective record only (no historical evaluation); RC1D's O21 evidence does not transfer"

_ms, _iso, _sha = C.ms, C.iso, C.sha256_json


def spec() -> dict:
    s = C.spec("RC1D")
    s.update(id=CONTRACT, version=CONTRACT_VERSION, successor_of=C.contract_id("RC1D"),
             evaluated="none (prospective only); its own clock from its first eligible forecast",
             input_cutoff=("4H bars with close <= decision; DVOL candles with available_at <= decision (stale > 6h = "
                           "missing); calendar = the frozen desk calendar (sha256 " + FROZEN_CALENDAR_SHA[:12] + ") merged "
                           "with current calendars retained by content hash, each admitted only when retrieved at or "
                           "before the decision and no older than 35 days there (release_calendar calendar-1.0.0)"),
             calendar_coverage=("no forecast unless every family (CPI, NFP, PPI, FOMC) covers [decision, max(decision + "
                                "24h, 72h window end)); otherwise the decision is recorded as abstained"),
             fit="RC1D's monthly fit procedure on RC1D's retained history, with RC1E's calendar as of the month start")
    return s


def contract_id() -> str:
    return f"{CONTRACT}/{CONTRACT_VERSION}/{_sha(spec())[:12]}"


CONTRACT_ID = contract_id()


def _say(msg):
    if not os.environ.get("RANGE_JOB_QUIET"):
        print(f"rc1e: {msg}")


def module_sha() -> str:
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def registration(base=BASE) -> dict | None:
    p = Path(base) / REGISTRATION
    try:
        doc = json.loads(p.read_text())
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) else None


def registered_ok(base=BASE) -> tuple:
    """(ok, reason): the registration exists, names this contract id, and accepts this module's exact bytes."""
    doc = registration(base)
    if doc is None:
        return False, f"{REGISTRATION} missing or unreadable"
    if doc.get("contract_id") != CONTRACT_ID:
        return False, f"registration names {doc.get('contract_id')!r}, this code implements {CONTRACT_ID}"
    if doc.get("spec_sha256") != hashlib.sha256(C.canonical(spec())).hexdigest():
        return False, "registered spec differs from this code's spec"
    accepted = {m.get("sha256") for m in doc.get("modules", []) if isinstance(m, dict)}
    if module_sha() not in accepted:
        return False, f"module sha256 {module_sha()[:12]} is not accepted by the registration"
    return True, "ok"


# --------------------------------------------------------------------------------------------
# Calendar
# --------------------------------------------------------------------------------------------
def frozen_bytes(base=BASE) -> bytes:
    raw = (Path(base) / FROZEN_CALENDAR).read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN_CALENDAR_SHA:
        raise RuntimeError(f"{FROZEN_CALENDAR} is not the pinned frozen calendar")
    return raw


def overlay_bytes(base=BASE) -> list:
    p = Path(base) / CURRENT_CALENDAR
    return [p.read_bytes()] if p.exists() else []


def calendar_at(cutoff, frozen_raw: bytes, overlays: list) -> dict:
    """RC1E's calendar as of `cutoff`: the frozen calendar (hash-pinned) merged with every overlay admitted there.
    Returns the merged calendar, the sorted release times (all families' scheduled events) and the identities."""
    fz = RCAL.load(frozen_raw, cutoff, expected_sha256=FROZEN_CALENDAR_SHA, frozen=True)
    ovs = [RCAL.load(raw, cutoff, max_age=MAX_AGE) for raw in overlays]
    merged = RCAL.merge(fz, *ovs)
    times = sorted({t for g in merged["families"].values() for t in g["scheduled"]})
    used = [{"sha256": o["sha256"], "families": {f: fd.get("state") for f, fd in o["families"].items()}} for o in ovs]
    return {"merged": merged, "releases": times, "frozen_sha256": fz["sha256"], "overlays": used,
            "admitted": sorted({o["sha256"] for o in ovs if any(fd.get("state") == "ok" for fd in o["families"].values())})}


def covered(merged: dict, start, end) -> tuple:
    """(True, None) when every family covers [start, end) - whether or not it has events there - else (False, reason)."""
    a, b = RCAL._t(start), RCAL._t(end)
    gaps = []
    for f in RCAL.FAMILIES:
        g = merged["families"].get(f)
        segs = (g or {}).get("coverage") or []
        if not any(x <= a and b <= y + dt.timedelta(seconds=1) for x, y in segs):
            ends = ", ".join(_iso(y) for _, y in segs) or "none"
            rej = "; ".join(f"{r['sha256']} {r['state']}" for r in (g or {}).get("rejected", [])) or "no rejected calendar"
            gaps.append(f"{f} coverage ends {ends} ({rej})")
    return (not gaps), ("; ".join(gaps) or None)


def feature_interval(decision: dt.datetime, prepared: dt.datetime) -> tuple:
    """The calendar interval every feature reads: [decision, max(decision + 24h, the 72h window's end))."""
    _, end72 = C.window("RC1D", decision, "72h", prepared)
    return decision, max(decision + dt.timedelta(hours=24), end72, decision + dt.timedelta(hours=72))


# --------------------------------------------------------------------------------------------
# Logs
# --------------------------------------------------------------------------------------------
def record(base, attempt, decision, state, run, t, **extra):
    row = {"attempt": attempt, "decision_utc": decision, "contract": CONTRACT_ID, "state": state, "t": t,
           "job": VERSION, "run": run, **extra}
    J._append(base, ATTEMPTS, row)
    _say(f"attempt {attempt}: {state}" + (f" ({extra['reason']})" if extra.get("reason") else ""))
    return row


def attempts_for(base, decision: str) -> list:
    return [r for r in J._rows(base, ATTEMPTS) if r.get("decision_utc") == decision]


def retain_overlay(base, raw: bytes) -> str:
    sha = hashlib.sha256(raw).hexdigest()
    path = Path(base) / CALENDARS / f"{sha}.json"
    if path.exists():
        if path.read_bytes() != raw:
            raise RuntimeError(f"retained calendar {path.name} differs from the bytes it names")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(raw)
        os.replace(tmp, path)
    return sha


def overlay_by_sha(base, sha: str) -> bytes:
    for p in (Path(base) / CALENDARS / f"{sha}.json", Path(base) / CURRENT_CALENDAR):
        if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == sha:
            return p.read_bytes()
    raise FileNotFoundError(f"current calendar {sha[:12]} not retained")


# --------------------------------------------------------------------------------------------
# Monthly fit
# --------------------------------------------------------------------------------------------
def fit_path(m0: dt.datetime, base=BASE) -> Path:
    return Path(base) / FITS / f"{m0:%Y-%m}.json"


def _frozen_style_csv(times: list) -> bytes:
    """A calendar file in the frozen CSV's row shape, for C.validate_fit's shape checks only."""
    lines = ["release_utc,event,release_date_local,local_time,source,method"]
    lines += [f"{_iso(t)},X,,,," for t in times]
    return ("\n".join(lines) + "\n").encode()


def validate_fit(doc: dict, m0: dt.datetime, base=BASE) -> None:
    """RC1D's fit checks (identity, shape, values) through C.validate_fit, plus RC1E's own calendar identity."""
    if not isinstance(doc, dict) or doc.get("contract") != CONTRACT_ID:
        raise C.FitInvalid(f"fit contract {doc.get('contract') if isinstance(doc, dict) else None!r} is not {CONTRACT_ID}")
    cal = doc.get("calendar") or {}
    if cal.get("frozen_sha256") != FROZEN_CALENDAR_SHA:
        raise C.FitInvalid("fit names a different frozen calendar")
    for sha in cal.get("overlays_admitted", []):
        overlay_by_sha(base, sha)                       # every calendar a fit names must be retained
    with tempfile.NamedTemporaryFile(suffix=".csv") as tmp:
        raw = _frozen_style_csv([])
        tmp.write(raw)
        tmp.flush()
        probe = dict(doc, contract=C.contract_id("RC1D"), calendar_sha256=hashlib.sha256(raw).hexdigest())
        C.validate_fit(probe, m0, Path(tmp.name), J.FROZEN_SPEC)


def load_fit(base, m0):
    path = fit_path(m0, base)
    if not path.exists():
        raise C.FitInvalid(f"no RC1E fit {path.name}; run refit first")
    raw = path.read_bytes()
    doc = json.loads(raw)
    validate_fit(doc, m0, base)
    return doc, hashlib.sha256(raw).hexdigest()


def refit(now=None, base=BASE, history=None, overlays=None):
    """Validate this month's RC1E fit if it exists; otherwise build it once from RC1D's retained history (the month's
    RC1D fit must exist and validate - it proves the history reaches the month start) with RC1E's calendar as of the
    month start. Records whether the coefficients equal RC1D's (they do while the calendars agree)."""
    now = now or J._now()
    m0 = dt.datetime(now.year, now.month, 1, tzinfo=UTC)
    path = fit_path(m0, base)
    if path.exists():
        load_fit(base, m0)
        _say(f"refit: {path.name} exists and validates")
        return path
    if not J.spec_ok():
        raise SystemExit("refit refused: range_model.py does not match the frozen specification")
    rc1d_doc, rc1d_sha = J.load_fit(base, m0)
    overlays = overlay_bytes(base) if overlays is None else overlays
    cal = calendar_at(m0, frozen_bytes(base), overlays)
    ok, why = covered(cal["merged"], COVER_FROM, m0 + dt.timedelta(hours=24))
    if not ok:
        raise RuntimeError(f"refit refused: calendar does not cover the training tail and the month start ({why})")
    if history is None:
        bars, dvol, links = J.history_chain(base)
        bars = [b for b in bars if R._t(b["open_utc"]) < m0]
        dvol = [r for r in dvol if R._t(r["open_utc"]) < m0]
        data = dict(rc1d_doc.get("data") or {}, chain=links)
    else:
        bars, dvol = history
        data = {"supplied": True}
    times = [R._t(b["open_utc"]) for b in bars]
    gaps = sum(1 for a, b in zip(times, times[1:]) if b - a != dt.timedelta(hours=4)) + sum(1 for b in bars if not J._bar_ok(b))
    if gaps or times[-1] != m0 - dt.timedelta(hours=4):
        raise RuntimeError(f"refit history not contiguous to the month start (gaps={gaps}, last={times[-1]})")
    panel = R.build_panel(bars, cal["releases"], dvol)
    fits, b0q = {}, {}
    for h, model in C.SELECTED.items():
        fm = R.fit(panel[h], model, m0)
        if fm is None:
            raise RuntimeError(f"refit: too few rows for {h}")
        fits[h] = {k: fm[k] for k in ("model", "beta", "terms", "n", "dropped_terms", "resid_q", "refit_utc")}
        fits[h]["terms"] = list(fits[h]["terms"])
        res0 = [r["y"] - r["b0"] for r in panel[h] if r["y"] is not None and r["target_close_utc"] <= _iso(m0)]
        b0q[h] = R._quantiles(res0)
    for sha in cal["admitted"]:
        retain_overlay(base, next(raw for raw in overlays if hashlib.sha256(raw).hexdigest() == sha))
    parity = all(fits[h]["beta"] == rc1d_doc["fits"][h]["beta"] and fits[h]["n"] == rc1d_doc["fits"][h]["n"]
                 for h in fits) and b0q == rc1d_doc["b0_resid_q"]
    doc = {"month": f"{m0:%Y-%m}", "refit_utc": _iso(m0), "spec_sha256": J.FROZEN_SPEC, "range_model": R.VERSION,
           "job": VERSION, "contract": CONTRACT_ID, "fits": fits, "b0_resid_q": b0q,
           "calendar": {"frozen_sha256": cal["frozen_sha256"], "overlays_admitted": cal["admitted"],
                        "overlays_seen": cal["overlays"], "release_calendar": RCAL.VERSION},
           "rc1d_fit": {"sha256": rc1d_sha, "identical_coefficients": parity},
           "bars": len(bars), "first_bar": bars[0]["open_utc"], "last_bar": bars[-1]["open_utc"], "data": data}
    validate_fit(doc, m0, base)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    _say(f"refit: wrote {path.name} (identical to RC1D's coefficients: {parity})")
    return path


# --------------------------------------------------------------------------------------------
# Build (pure)
# --------------------------------------------------------------------------------------------
def build(bars, dvol_rows, fit_doc, fit_sha, prepared: dt.datetime, sources: dict, cal: dict):
    """The input bundle and the three RC1E forecast documents. Pure: no I/O. `cal` = calendar_at(decision, ...)."""
    releases = cal["releases"]
    decision = R._t(bars[-1]["close_utc"])
    keep = bars[-J.BUNDLE_BARS:]
    dv = [r for r in dvol_rows if decision - dt.timedelta(hours=J.BUNDLE_DVOL_H) <= R._t(r["available_at_utc"]) <= decision]
    a, b = feature_interval(decision, prepared)
    bundle = {"schema": "range-rc1e-input-bundle/1", "decision_utc": _iso(decision), "prepared_utc": _iso(prepared),
              "contract": CONTRACT_ID, "range_model": R.VERSION, "spec_sha256": J.FROZEN_SPEC,
              "bars": [{k: x[k] for k in ("open_utc", "close_utc", "open", "high", "low", "close")} for x in keep],
              "dvol": [{k: r[k] for k in ("open_utc", "available_at_utc", "dvol")} for r in dv],
              "availability": {"bars": "closed 4H bars with close <= decision",
                               "dvol": "candle stamped T admitted at T+1h; stale beyond 6h = missing",
                               "calendar": "frozen (hash-pinned) + current calendars retrieved <= decision and <= 35 days old"},
              "sources": sources,
              "calendar": {"frozen_sha256": cal["frozen_sha256"], "overlays_admitted": cal["admitted"],
                           "overlays_seen": cal["overlays"], "release_calendar": RCAL.VERSION,
                           "covered_utc": [_iso(a), _iso(b)]},
              "fit": {"month": fit_doc["month"], "sha256": fit_sha}, "features": {}}
    docs, points = [], {}
    ref = keep[-1]["close"]
    for h in C.HOURS:
        start, end = C.window("RC1D", decision, h, prepared)       # RC1E keeps RC1D's window rule
        row = C.decision_row(keep, releases, dv, h, start, end)
        if row is None:
            raise RuntimeError(f"{h}: too little history for features")
        vals = C.values(fit_doc["fits"][h], fit_doc["b0_resid_q"][h], row)
        points[h] = vals["B2"]["point"]
        bundle["features"][h] = {k: row[k] for k in (*R.MODEL_TERMS["B2"], "b0", "start_utc", "end_utc")}
        ans = RCAL.window(cal["merged"], start, end)
        inside = [x for x in releases if start <= x < end]
        regime = ("releases inside the window: " + ", ".join(_iso(x) for x in inside)) if inside else \
            "no CPI/NFP/PPI/FOMC release inside the window (verified by every family's coverage)"
        regime += f"; calendar answer {ans['state']}; GDP/PCE (BEA) not carried"
        docs.append({"h": h, "start": start, "end": end, "vals": vals, "regime": regime})
    bsha = _sha(bundle)
    viol = C.coherence_violations(points)
    out = []
    for d in docs:
        v = d["vals"]
        note = (f"Contract {CONTRACT_ID} (successor of {C.contract_id('RC1D')}: same windows, inputs, model and losses; "
                f"calendar merged and coverage-checked). point = OLS fit value (loss-bearing); q10/q50/q90 = point + fit "
                f"residual quantiles. Decision {_iso(decision)}; window starts "
                f"{int((d['start'] - decision).total_seconds() // 60)} min later. Model {R.VERSION} (spec "
                f"{J.FROZEN_SPEC[:12]}), RC1E fit {fit_doc['month']} sha256 {fit_sha[:12]}, {VERSION}. Status: {STATUS}. "
                f"Coherence diagnostic (not applied): {', '.join(viol) or 'none'}. Ref close {ref}; point range "
                f"~{ref * (math.exp(math.exp(v['B2']['point'])) - 1):.0f} pts over the full window. Not a direction, not a "
                f"probability, not a remaining-range forecast once the window has started.")
        out.append({
            "id": f"{ID_PREFIX}{d['h']}-{decision:%Y%m%dT%H%MZ}", "code_version": f"{R.VERSION} / {C.VERSION} / {VERSION}",
            "contract": CONTRACT_ID, "decision_utc": _iso(decision), "input_bundle": bsha, "snapshot_hash": bsha,
            "instrument": "BTCUSDT perp, Binance last price", "reference_price": ref,
            "start_utc": _iso(d["start"]), "horizon_utc": _iso(d["end"]), "made_utc": _iso(prepared), "package": J.PACKAGE,
            "event_regime": d["regime"][:2000], "note": note[:2000],
            "events": [C.event(f"B2 range model {R.VERSION}", v["B2"]), C.event("B0 persistence baseline", v["B0"])],
        })
    return bundle, bsha, out


# --------------------------------------------------------------------------------------------
# Forecast: prepare -> freeze (one transaction) -> [workflow push] -> confirm
# --------------------------------------------------------------------------------------------
def reconcile(base, now_ms, run):
    from registration import restore_sources
    from storage import read_json
    manifest = read_json(Path(base) / "state/forecast_manifest.json", {})
    mine = [fid for fid in manifest if fid.startswith(ID_PREFIX)]
    if mine:
        fixed = restore_sources(base, mine)
        if fixed:
            _say(f"reconcile: restored sources {fixed}")
    pubs = {r["attempt"] for r in J._rows(base, PUBLICATIONS)}
    latest = {}
    for r in J._rows(base, ATTEMPTS):
        latest[r["attempt"]] = r
    for att, r in latest.items():
        if r["state"] == "frozen" and att not in pubs and r.get("start_ms") and now_ms >= r["start_ms"]:
            record(base, att, r["decision_utc"], "unconfirmed", run, now_ms, ids=r.get("ids"), start_ms=r["start_ms"],
                   reason="window started without a recorded publication confirmation; ineligible")


def forecast(now=None, base=BASE, bars=None, dvol=None, clock=None, run=None, hooks=None, dvol_state="ok",
             dvol_report=None, sources=None, opener=None, overlays=None):
    """One RC1E attempt for the last closed 4H decision. Returns (state, ids). Every outcome is logged.
    States: frozen | existing | abstained (calendar coverage); refusals raise."""
    from registration import register_batch, restore_sources
    from storage import read_json
    now = now or J._now()
    clock = clock or (lambda: int(time.time() * 1000))
    run = run or J.run_meta()
    ok, why = registered_ok(base)
    if not ok:
        raise SystemExit(f"forecast refused: {why}")
    if not J.spec_ok():
        raise SystemExit("forecast refused: range_model.py does not match the frozen specification")
    reconcile(base, clock(), run)
    tag = run.get("run_id") or clock()
    decision_guess = _iso(J.last_boundary(now))
    attempt = f"rc1e:{decision_guess}#{tag}"
    try:
        if bars is None:
            bars, bmeta = J.fetch_recent_bars(now, opener=opener)
            sources = dict(sources or {}, bars=bmeta)
        if dvol is None:
            dvol_state, dvol, dmeta = J.fetch_recent_dvol(now, opener=opener)
            dvol_report = dmeta
            sources = dict(sources or {}, dvol=dmeta)
    except Exception as exc:
        record(base, attempt, decision_guess, "failed", run, clock(), reason=f"input retrieval: {type(exc).__name__}: {exc}"[:300])
        raise
    decision = R._t(bars[-1]["close_utc"])
    dstr = _iso(decision)
    attempt = f"rc1e:{dstr}#{tag}"
    manifest = read_json(Path(base) / "state/forecast_manifest.json", {})
    ids = [f"{ID_PREFIX}{h}-{decision:%Y%m%dT%H%MZ}" for h in C.HOURS]
    if all(i in manifest for i in ids):
        restore_sources(base, ids)
        _say(f"forecast: {dstr} already registered ({', '.join(ids)})")
        return "existing", ids
    prior = [r for r in attempts_for(base, dstr) if r.get("start_ms") or r.get("state") == "abstained"]
    if prior or any(i in manifest for i in ids):
        raise J.AttemptRefused(f"{dstr}: an earlier RC1E attempt recorded an outcome "
                               f"({prior[-1]['state'] if prior else 'partial manifest'}); not retried")
    age_h = (now - decision).total_seconds() / 3600
    if not 0 <= age_h <= J.MAX_DECISION_AGE_H:
        record(base, attempt, dstr, "skipped", run, clock(), reason=f"stale decision ({age_h:.2f}h > {J.MAX_DECISION_AGE_H}h)")
        raise J.StaleDecision(f"decision close {dstr} is {age_h:.2f}h from now")
    overlays = overlay_bytes(base) if overlays is None else overlays
    try:
        fit_doc, fit_sha = load_fit(base, dt.datetime(decision.year, decision.month, 1, tzinfo=UTC))
        admit = C.admit_dvol(dvol_state, dvol, decision, dvol_report or {}, "live")
        prepared = C.from_ms(clock()).replace(microsecond=0)
        cal = calendar_at(decision, frozen_bytes(base), overlays)
        a, b = feature_interval(decision, prepared)
        good, why = covered(cal["merged"], a, b)
        if not good:
            record(base, attempt, dstr, "abstained", run, clock(), reason=f"calendar coverage: {why}"[:600],
                   covered_needed=[_iso(a), _iso(b)])
            return "abstained", []
        bundle, bsha, docs = build(bars, dvol, fit_doc, fit_sha, prepared, dict(sources or {}, dvol_admissibility=admit), cal)
    except Exception as exc:
        record(base, attempt, dstr, "failed", run, clock(), reason=f"{type(exc).__name__}: {exc}"[:300])
        raise
    start_ms = min(_ms(R._t(d["start_utc"])) for d in docs)
    window = {"ids": ids, "start_ms": start_ms, "bundle": bsha}
    frozen_at = clock()
    if start_ms - frozen_at < C.MIN_MARGIN_S * 1000:
        record(base, attempt, dstr, "abandoned", run, frozen_at, reason="clock reached the freezing margin before the window start", **window)
        raise RuntimeError(f"{dstr}: freezing margin reached; abandoned")
    J.write_blob(base, f"{INPUTS}/{decision:%Y-%m}", bundle)
    for sha in cal["admitted"]:
        retain_overlay(base, next(raw for raw in overlays if hashlib.sha256(raw).hexdigest() == sha))
    record(base, attempt, dstr, "prepared", run, frozen_at, **window)
    items = [(f"registry/{d['id']}.json", J._raw(d)) for d in docs]
    meta = {"attempt": attempt, "contract": CONTRACT_ID, "code_commit": run.get("code_commit"),
            "prepared": _ms(prepared), "publication": f"see {PUBLICATIONS}"}
    try:
        register_batch(base, items, frozen_at, meta, hooks=hooks)
    except Exception as exc:
        after = read_json(Path(base) / "state/forecast_manifest.json", {})
        if all(i in after and after[i].get("attempt") == attempt for i in ids):
            restore_sources(base, ids)
            _say(f"forecast: registered despite a post-commit error ({exc}); sources restored")
        else:
            record(base, attempt, dstr, "failed", run, clock(), reason=f"registration: {type(exc).__name__}: {exc}"[:300], **window)
            raise
    record(base, attempt, dstr, "frozen", run, frozen_at, **window)
    return "frozen", ids


def confirm(base=BASE, clock=None, remote=None, run=None):
    """Record remote confirmation for frozen RC1E attempts not yet confirmed (RC1D's method, RC1E's files)."""
    from storage import read_json
    clock = clock or (lambda: int(time.time() * 1000))
    run = run or J.run_meta()
    remote = remote or J._remote_manifest
    pubs = {r["attempt"] for r in J._rows(base, PUBLICATIONS)}
    latest = {}
    for r in J._rows(base, ATTEMPTS):
        latest[r["attempt"]] = r
    pending = [r for a, r in latest.items() if r["state"] == "frozen" and a not in pubs]
    if not pending:
        _say("confirm: nothing pending")
        return []
    local = read_json(Path(base) / "state/forecast_manifest.json", {})
    commit, remote_manifest = remote()
    t = clock()
    out = []
    for r in pending:
        if not all(i in remote_manifest and remote_manifest[i]["sha256"] == local[i]["sha256"] for i in r["ids"]):
            _say(f"confirm: {r['attempt']} not on the remote yet")
            continue
        row = {"attempt": r["attempt"], "ids": r["ids"], "commit": commit, "confirmed": t, "start_ms": r["start_ms"],
               "eligible": t < r["start_ms"], "method": "git fetch origin; manifest entries and hashes match", "run": run}
        J._append(base, PUBLICATIONS, row)
        record(base, r["attempt"], r["decision_utc"], "published" if row["eligible"] else "published-late", run, t,
               ids=r["ids"], start_ms=r["start_ms"], commit=commit)
        out.append(row)
    return out


# --------------------------------------------------------------------------------------------
# Validation and scoring (used by scoring.py)
# --------------------------------------------------------------------------------------------
def _as_rc1d(fid):
    return "range-rc1d-" + fid[len(ID_PREFIX):] if isinstance(fid, str) and fid.startswith(ID_PREFIX) else None


def validate(doc, fid=None, entry=None, publication=None) -> list:
    """Semantic checks for an RC1E record: RC1D's checks (C.validate_rc1d - RC1E shares its windows, events and
    manifest rules) applied with this contract id, plus RC1E's id prefix. Never raises; [] = well formed."""
    if not isinstance(doc, dict):
        return ["document is not an object"]
    fid = fid if fid is not None else doc.get("id")
    alias = _as_rc1d(fid)
    if alias is None or doc.get("id") != fid:
        return [f"id {fid!r} is not {ID_PREFIX}<4h|24h|72h>-<YYYYmmddTHHMMZ> or differs from the document"]
    d2 = dict(doc, id=alias)
    e2 = dict(entry, id=alias, source=f"registry/{alias}.json") if isinstance(entry, dict) else entry
    if isinstance(entry, dict) and (entry.get("id", fid) != fid or entry.get("source") != f"registry/{fid}.json"):
        return ["manifest id/source inconsistent with the record"]
    p2 = publication
    if isinstance(publication, dict) and isinstance(publication.get("ids"), list):
        p2 = dict(publication, ids=[_as_rc1d(i) or i for i in publication["ids"]])
    errs = C.validate_rc1d(d2, alias, e2, p2, contracts={CONTRACT_ID})
    if isinstance(entry, dict) and entry.get("contract") not in (None, CONTRACT_ID):
        errs.append(f"manifest contract {entry.get('contract')!r} is not {CONTRACT_ID}")
    if isinstance(entry, dict) and not str(entry.get("attempt", "")).startswith("rc1e:"):
        errs.append("manifest attempt is not an RC1E attempt")
    return [e.replace("range-rc1d-", ID_PREFIX).replace("RC1D window", "RC1E (RC1D-rule) window") for e in errs]


def publications(base) -> dict:
    out = {}
    for row in J._rows(base, PUBLICATIONS):
        if isinstance(row, dict) and isinstance(row.get("attempt"), str):
            out.setdefault(row["attempt"], row)
    return out


def score(base=BASE, now=None, fetch=None):
    import scoring
    now = now or J._now()
    attempts = []
    kw = {"fetch": fetch} if fetch else {}
    _, new, pending, alerts = scoring.score_registry(base, C.ms(now), f"{VERSION} hourly scoring",
                                                     only_prefix=ID_PREFIX, attempts=attempts, **kw)
    for a in attempts:
        J._append(base, SCORING, dict(a, t=_iso(now), job=VERSION))
    for a in alerts:
        _say(f"scoring: {a}")
    _say(f"scoring: {len(new)} new record(s), {pending} pending")
    status(base, now)
    return new, pending, alerts


# --------------------------------------------------------------------------------------------
# Status and replay
# --------------------------------------------------------------------------------------------
def status(base=BASE, now=None):
    from storage import read_json, read_rows
    now = now or J._now()
    latest = {}
    for r in J._rows(base, ATTEMPTS):
        latest[r["attempt"]] = r
    states = {}
    for r in latest.values():
        states[r["state"]] = states.get(r["state"], 0) + 1
    manifest = read_json(Path(base) / "state/forecast_manifest.json", {})
    mine = sorted(fid for fid in manifest if fid.startswith(ID_PREFIX))
    scores = [r for r in read_rows(Path(base) / "registry/scores.jsonl") if str(r.get("id", "")).startswith(ID_PREFIX)]
    by_status = {}
    for r in scores:
        by_status[r.get("status")] = by_status.get(r.get("status"), 0) + 1
    try:
        cal = calendar_at(now, frozen_bytes(base), overlay_bytes(base))
        cover = {f: [_iso(y) for _, y in g.get("coverage", [])][-1:] for f, g in cal["merged"]["families"].items()}
        ends = [RCAL._t(v[0]) for v in cover.values() if v]
        cal_note = {"coverage_end_by_family": cover, "admitted_overlays": cal["admitted"]}
        limits = [min(ends) - dt.timedelta(hours=73)] if ends else []
        for raw in overlay_bytes(base):
            rt = RCAL.parse(raw).get("families", {})
            rts = [fd.get("retrieved_utc") for fd in rt.values() if fd.get("retrieved_utc")]
            if rts:
                cal_note["overlay_expires_utc"] = _iso(min(rts) + MAX_AGE)
                limits.append(min(rts) + MAX_AGE)
        # after the overlay expires only the frozen calendar remains, whose coverage has ended: nothing is forecastable
        cal_note["forecastable_until_utc"] = _iso(min(limits)) if limits else None
    except Exception as exc:                            # status never raises
        cal_note = {"error": f"{type(exc).__name__}: {exc}"[:300]}
    ok, why = registered_ok(base)
    st = {"schema": "range-rc1e-status/1", "generated_utc": _iso(now), "job": VERSION, "contract": CONTRACT_ID,
          "registration": {"ok": ok, "reason": why}, "attempts_by_state": states, "registered_forecasts": len(mine),
          "latest_forecast": mine[-1] if mine else None, "scores_by_status": by_status, "calendar": cal_note,
          "status": STATUS}
    (Path(base) / STATUS_JSON).parent.mkdir(parents=True, exist_ok=True)
    (Path(base) / STATUS_JSON).write_text(json.dumps(st, indent=1, sort_keys=True) + "\n")
    md = [f"# RC1E range stream ({VERSION})", "", f"Generated {st['generated_utc']}. Contract `{CONTRACT_ID}`.", "",
          f"- Registration: {'ok' if ok else 'NOT OK - ' + why}",
          f"- Attempts by state: {json.dumps(states, sort_keys=True)}",
          f"- Registered forecasts: {len(mine)}; latest {st['latest_forecast']}",
          f"- Scores by status: {json.dumps(by_status, sort_keys=True)}",
          f"- Calendar: {json.dumps(cal_note, sort_keys=True)}", "", STATUS, ""]
    (Path(base) / STATUS_MD).write_text("\n".join(md))
    return st


def replay(fid, base=BASE):
    """Rebuild a registered RC1E forecast offline from its retained bundle, the RC1E fit it names and the calendars
    it names (each resolved by content hash), and compare with the frozen bytes."""
    from storage import read_json
    base = Path(base)
    entry = read_json(base / "state/forecast_manifest.json", {})[fid]
    frozen = json.loads((base / entry["frozen"]).read_bytes())
    bsha = frozen["input_bundle"]
    decision = R._t(frozen["decision_utc"])
    got, bundle = J.read_blob(base / INPUTS / f"{decision:%Y-%m}" / f"{bsha}.json.gz")
    if got != bsha:
        raise ValueError(f"input bundle altered: {got[:12]} != {bsha[:12]}")
    if bundle.get("contract") != CONTRACT_ID:
        raise ValueError(f"bundle contract {bundle.get('contract')} is not implemented by this code")
    m0 = dt.datetime(decision.year, decision.month, 1, tzinfo=UTC)
    rel = f"{FITS}/{m0:%Y-%m}.json"
    fit_raw = (base / rel).read_bytes()
    if hashlib.sha256(fit_raw).hexdigest() != bundle["fit"]["sha256"]:
        import retained as K
        fit_raw = K.git_blob(base, rel, bundle["fit"]["sha256"])
        if fit_raw is None:
            raise ValueError(f"fit {rel} version {bundle['fit']['sha256'][:12]} not found")
    fit_doc = json.loads(fit_raw)
    validate_fit(fit_doc, m0, base)
    overlays = [overlay_by_sha(base, s) for s in bundle["calendar"]["overlays_admitted"]]
    cal = calendar_at(decision, frozen_bytes(base), overlays)
    rebuilt, sha2, docs = build([dict(b) for b in bundle["bars"]], bundle["dvol"], fit_doc, bundle["fit"]["sha256"],
                                R._t(bundle["prepared_utc"]), bundle["sources"], cal)
    if sha2 != bsha and not J.replay_bundle_matches(bundle, rebuilt):
        raise ValueError("rebuilt bundle differs from the retained bundle")
    mine = next(d for d in docs if d["id"] == fid)
    if (mine["events"] != frozen["events"] or mine["start_utc"] != frozen["start_utc"]
            or mine["horizon_utc"] != frozen["horizon_utc"]):
        raise ValueError("replay does not reproduce the registered events")
    return dict(mine, _replay={"bundle": bsha, "rebuilt_bundle": sha2,
                               "comparison": "exact" if sha2 == bsha else "float features within 1e-12"})


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else ""
    if cmd == "refit":
        refit()
    elif cmd == "forecast":
        try:
            state, ids = forecast()
            _say(f"forecast: {state} {' '.join(ids)}")
        except J.StaleDecision as exc:
            _say(f"forecast skipped: {exc}")
        except J.AttemptRefused as exc:
            _say(f"forecast refused: {exc}")
    elif cmd == "confirm":
        confirm()
    elif cmd == "score":
        score()
    elif cmd == "status":
        status()
    elif cmd == "replay" and len(argv) > 1:
        print(json.dumps(replay(argv[1]), indent=1))
    else:
        raise SystemExit("usage: python -m research_tools.range_rc1e refit|forecast|confirm|score|status|replay <id>")


if __name__ == "__main__":
    main()
