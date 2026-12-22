#!/usr/bin/env python3
"""service_status - one summary of what has stopped, and the incident it belongs to (service-status-1.0.0, repo 2.33.0).

Why. Dec 1-21 2026 every market-study run failed for three weeks. The repository's own report said so, the dispatcher's
check failed every 15 minutes, and nobody was told: the reads looked at the collector and the range forecasts, which were
healthy. This module reads the structured fields of every status report (never their English), judges each service on the
caller's own clock, and keeps apart four things that were being read as one:

  stopped     its newest opportunities are failing now
  recovering  its newest opportunity succeeded; the rolling window still holds older misses (they stay misses)
  degraded    it runs, but a deadline, a share or a dependency needs attention
  unknown     the evidence is missing, malformed, stale or dated in the future. Unknown is never healthy.

A healthy collector cannot cover for a failed study: every service has its own line and the headline is the worst one.
`legacy` services (state v1, superseded by v2 under the 2.31.0 rule) are listed apart and never set the headline.

Pure and stdlib only. evaluate(load, now) takes any loader (path -> text or None), so the desk package ships this file
byte for byte and reads the same reports over HTTPS (desk_pull.repository_health).

Incidents. lifecycle(open, doc, now) -> (open, ops). One incident per service from its first failure to a verified
recovery (two good evaluations at least MIN_RECOVERY apart, with a success newer than the failure). It escalates once at
each age in ESCALATE_H, stops escalating when acknowledged, and closes only on the verified recovery. notify() writes
those operations to GitHub issues of this repository: GitHub mails and pushes the owner, no Claude conversation is
needed. It is a dry run unless SERVICE_NOTIFY=live. It cannot see a day on which neither GitHub's own schedule nor the
external timer starts any job; only an outside dead-man service could, and the operator declined one (Nov 11 2026).

    python service_status.py                 print the summary
    python service_status.py --write         write reports/service_status.{json,md} (the collector's health step)
    python service_status.py --notify        plan or, with SERVICE_NOTIFY=live, perform the issue operations
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

VERSION = "service-status-1.0.0"
SCHEMA = "service-status/1"
UTC = dt.timezone.utc
MIN, HOUR = 60, 3600
SKEW = 5 * MIN                                       # a clock further ahead than this is wrong, not early
# report -> (path, seconds after which it no longer describes the present)
REPORTS = {
    "health": ("reports/health.json", 90 * MIN),
    "studies": ("reports/market_study_health.json", 90 * MIN),
    "range": ("reports/range_status.json", 5 * HOUR),
    "rc1e": ("reports/range_rc1e_status.json", 5 * HOUR),
    "b1": ("reports/companion_b1.json", 9 * HOUR),
    "ps1": ("reports/paper_ps1.json", 9 * HOUR),
}
HORIZONS = ("4h", "24h", "72h")
# program -> (title, seconds between opportunities, trailing misses that mean stopped)
PROGRAMS = {
    "turnover": ("turnover study", 4 * HOUR, 2), "range": ("range calibration study", 4 * HOUR, 2),
    "state_v2": ("state v2 study", HOUR, 2), "paired": ("paired flow study", 15 * MIN, 4),
}
PILOTS = {"stress": ("exchange stress capture", 30 * MIN, 3), "liquidations": ("liquidation revision capture", 15 * MIN, 4),
          "options": ("options capture", HOUR, 2)}
ROLLING_MIN = 0.8                                    # the 24 h service target: an operational line, not a research threshold
TOKEN_WARN_D = 30
CALENDAR_MAX_AGE_D, CALENDAR_WARN_D = 35, 10
TIMER_SILENT = 45 * MIN
ORDER = {"stopped": 0, "unknown": 1, "degraded": 2, "recovering": 3, "ok": 4}
ESCALATE_H = (0, 2, 12, 24, 48, 96, 168)
MIN_RECOVERY = 10 * MIN


# ------------------------------------------------------------------------------------------------------ clocks
def instant(x):
    """A UTC instant from an ISO string with an offset or integer epoch milliseconds; None when it is neither."""
    if isinstance(x, bool) or x is None:
        return None
    if isinstance(x, (int, float)):
        try:
            return dt.datetime.fromtimestamp(x / 1000, UTC) if x > 1e11 else None
        except (OverflowError, OSError, ValueError):
            return None
    try:
        t = dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t.astimezone(UTC) if t.tzinfo else None


def iso(t):
    return None if t is None else t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) and x == x else None


def _d(x, *path):
    for k in path:
        x = x.get(k) if isinstance(x, dict) else None
    return x


class Report:
    """One status file: parsed, dated and judged on the caller's clock. `state`: fresh | stale | missing | malformed |
    undated | future."""

    def __init__(self, name, path, max_age, text, now):
        self.name, self.path, self.doc, self.at, self.age = name, path, None, None, None
        if text is None:
            self.state = "missing"
            return
        try:
            doc = json.loads(text)
        except (ValueError, TypeError):
            doc = None
        if not isinstance(doc, dict):
            self.state = "malformed"
            return
        self.doc, self.at = doc, instant(doc.get("generated_utc")) or instant(doc.get("generated_ms"))
        if self.at is None:
            self.state = "undated"
            return
        self.age = (now - self.at).total_seconds()
        self.state = "future" if self.age < -SKEW else "stale" if self.age > max_age else "fresh"

    def why(self):
        return {"missing": f"{self.path} could not be read", "malformed": f"{self.path} is not valid JSON",
                "undated": f"{self.path} carries no generation time",
                "future": f"{self.path} is dated {iso(self.at)}, ahead of this clock",
                "stale": f"{self.path} was last written {iso(self.at)}"}.get(self.state, "")

    def evidence(self, field=""):
        return {"path": self.path, "field": field, "generated_utc": iso(self.at),
                "age_min": None if self.age is None else round(self.age / 60, 1), "state": self.state}


def _check(cid, title, state, detail, *, since=None, last=None, affected="", action="", owner="desk", kind="production",
           evidence=(), rolling=None):
    return {"id": cid, "title": title, "state": state, "kind": kind, "detail": detail, "since_utc": iso(since),
            "last_success_utc": iso(last), "affected": affected, "action": action, "owner": owner,
            "evidence": list(evidence), "rolling_24h": rolling}


# ------------------------------------------------------------------------------------------------------ checks
def _collector(h, now):
    ev = [h.evidence("source.service")]
    aff = "every report and study that reads new market data"
    act = "open the Collector runs in GitHub Actions; if none started, check the external timer"
    svc = _d(h.doc, "source", "service")
    last = instant(_d(svc, "last_success_utc"))
    if not isinstance(svc, dict) or last is None:
        return _check("collector", "data collector", "unknown", h.why() or "health.json has no service record", affected=aff,
                      action=act, evidence=ev)
    age = (now - last).total_seconds()
    if age < -SKEW:
        return _check("collector", "data collector", "unknown", f"its last success is dated {iso(last)}, ahead of this clock",
                      affected=aff, action=act, evidence=ev)
    if age > 90 * MIN:
        return _check("collector", "data collector", "stopped", f"no critical success for {age / 60:.0f} min", since=last, last=last,
                      affected=aff, action=act, evidence=ev)
    cov = _d(h.doc, "source", "coverage_24h") or {}
    n, k = _num(cov.get("intervals")), _num(cov.get("intervals_with_successful_automated_run"))
    roll = {"due": n, "successful": k, "coverage": None if not n or k is None else round(k / n, 4)}
    st = "degraded" if age > 45 * MIN or (roll["coverage"] is not None and roll["coverage"] < ROLLING_MIN) else "ok"
    return _check("collector", "data collector", st, f"last critical success {age / 60:.0f} min ago", last=last, affected=aff,
                  action=act if st != "ok" else "", evidence=ev, rolling=roll)


def _timer(h, now, arrivals):
    """The external timer starts nearly every job. `arrivals`: the last arrival read directly (the notifier has it)."""
    t = _d(h.doc, "monitors", "external_timer") or {}
    last = instant(arrivals) if arrivals is not None else instant(t.get("last_arrival_utc"))
    ev = [h.evidence("monitors.external_timer") if arrivals is None else
          {"path": "GitHub Actions API: recovery.yml workflow_dispatch runs", "field": "last arrival", "state": "fresh",
           "generated_utc": iso(now), "age_min": 0.0}]
    aff = "almost every scheduled job: collection, range forecasts, scoring and the studies"
    act = "open cron-job.org job 8579326 and its last response; a 401 means the token expired"
    if last is None or (last - now).total_seconds() > SKEW:
        return _check("external-timer", "external timer", "unknown", h.why() or "no arrival on record", affected=aff, action=act,
                      owner="operator", evidence=ev)
    age = (now - last).total_seconds()
    if age <= TIMER_SILENT:
        return _check("external-timer", "external timer", "ok", f"last arrival {age / 60:.0f} min ago; {t.get('on_time')} of "
                      f"{t.get('opportunities')} on time in 24 h", last=last, affected=aff, owner="operator", evidence=ev)
    if arrivals is None and h.state != "fresh":
        return _check("external-timer", "external timer", "unknown", f"no evidence of an arrival since {iso(last)}; the report that "
                      "records them is stale too", since=last, last=last, affected=aff, action=act, owner="operator", evidence=ev)
    return _check("external-timer", "external timer", "stopped", f"no arrival for {age / 60:.0f} min", since=last, last=last,
                  affected=aff, action=act, owner="operator", evidence=ev)


def _token(timer_text, now):
    path = "docs/acceptance/timer.json"
    act = ("read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in "
           "docs/acceptance/timer.json; never paste the token")
    aff = "the external timer; when the token expires every timed job stops"
    try:
        tok = json.loads(timer_text)["token"]
        assert isinstance(tok, dict)
    except (ValueError, TypeError, KeyError, AssertionError):
        return _check("timer-token", "timer credential", "unknown", f"{path} could not be read", kind="deadline", affected=aff,
                      action=act, owner="operator")
    ev = [{"path": path, "field": "token.expires_utc", "generated_utc": None, "age_min": None, "state": "declared"}]
    exp, early = instant(tok.get("expires_utc")), instant(tok.get("earliest_possible_expiry_utc"))
    if exp is None:
        d = "its expiry was never recorded"
        if tok.get("expires_utc") is not None:
            d = "the recorded expiry is not a time"
        if early is not None:
            d += f"; it could be as early as {iso(early)}"
        return _check("timer-token", "timer credential", "unknown", d, kind="deadline", affected=aff, action=act, owner="operator",
                      evidence=ev)
    days = (exp - now).total_seconds() / 86400
    if days <= 0:
        return _check("timer-token", "timer credential", "stopped", f"it expired {iso(exp)}", since=exp, kind="deadline", affected=aff,
                      action="make a new token for this repository's Actions and put it in the cron-job.org job", owner="operator", evidence=ev)
    st = "degraded" if days <= TOKEN_WARN_D else "ok"
    return _check("timer-token", "timer credential", st, f"expires {iso(exp)}, in {days:.0f} days", kind="deadline", affected=aff,
                  action="rotate it now" if st != "ok" else "", owner="operator", evidence=ev)


def _monitors(h, now):
    ev, m = [h.evidence("monitors")], _d(h.doc, "monitors")
    if h.state != "fresh" or not isinstance(m, dict):
        return _check("monitors", "scheduled monitors", "unknown", h.why() or "no monitor record", kind="monitoring", evidence=ev,
                      affected="whether anything would be noticed", action="run Collector watchdog by hand in GitHub Actions")
    bad = sorted(set((m.get("could_not_execute") or []) + (["native monitors"] if m.get("state") != "fresh" else [])
                     + (["recovery dispatcher"] if m.get("dispatcher_state") != "fresh" else [])))
    never = [k for k, v in (m.get("recovery_checks") or {}).items() if not _d(v, "last_executed")]
    st = "degraded" if bad or never else "ok"
    return _check("monitors", "scheduled monitors", st, "running" if st == "ok" else "not running: " + ", ".join(bad + never),
                  kind="monitoring", evidence=ev, affected="whether anything would be noticed",
                  action="" if st == "ok" else "run the named workflow by hand in GitHub Actions")


def _range(r, now):
    aff, act = "range forecasts; forecast-range multiples are withheld", "open the Range forecasts runs in GitHub Actions"
    ev, cur = [r.evidence("current")], _d(r.doc, "current")
    if not isinstance(cur, dict):
        return _check("range-rc1d", "range forecasts (RC1D)", "unknown", r.why() or "no `current` block", affected=aff, action=act, evidence=ev)
    good, bad = [], []
    for h in HORIZONS:                              # a horizon the file does not mention is a missing forecast, not silence
        until = instant(_d(cur, h, "valid_until_utc"))
        (good if _d(cur, h, "state") == "valid-current" and until is not None and until > now else bad).append(h)
    last = max((x for x in (instant(_d(cur, h, "decision_utc")) for h in HORIZONS) if x), default=None)
    integ = r.doc.get("integrity_failures")
    if integ or not isinstance(integ, list):
        return _check("range-rc1d", "range forecasts (RC1D)", "stopped", "record integrity failure or no integrity list", last=last,
                      affected=aff, action="treat the whole stream as unavailable until it is explained", evidence=ev)
    if r.state == "future":
        return _check("range-rc1d", "range forecasts (RC1D)", "unknown", r.why(), affected=aff, action=act, evidence=ev)
    if bad:
        ends = [x for x in (instant(_d(cur, h, "valid_until_utc")) for h in bad) if x and x <= now]
        return _check("range-rc1d", "range forecasts (RC1D)", "stopped" if len(bad) == len(HORIZONS) else "degraded",
                      f"no current forecast at {', '.join(bad)}", since=min(ends) if ends else None, last=last, affected=aff,
                      action=act, evidence=ev)
    return _check("range-rc1d", "range forecasts (RC1D)", "ok", "all three horizons current", last=last, affected=aff, evidence=ev)


def _scoring(r, now):
    ev, sc = [r.evidence("scoring")], _d(r.doc, "scoring")
    aff = "graded range record"
    if not isinstance(sc, dict) or r.state in ("missing", "malformed", "future") or any(not isinstance(sc.get(h), dict) for h in HORIZONS):
        return _check("range-scoring", "range scoring", "unknown", r.why() or "a horizon has no scoring record", affected=aff,
                      action="open the Range score runs in GitHub Actions", evidence=ev)
    late = {h: (_num(sc[h].get("overdue")) or 0) + (_num(sc[h].get("scoring-failed")) or 0) for h in HORIZONS}
    if r.state != "fresh":
        return _check("range-scoring", "range scoring", "unknown", r.why(), affected=aff, action="open the Range score runs", evidence=ev)
    n = sum(late.values())
    return _check("range-scoring", "range scoring", "stopped" if n else "ok", f"{n} overdue or failed" if n else "no backlog",
                  affected=aff, action="open the Range score runs in GitHub Actions" if n else "", evidence=ev)


def due_decision(now, grace=75 * MIN):
    """The newest 4H decision whose publication should be over."""
    t = now - dt.timedelta(seconds=grace)
    return t.replace(hour=t.hour // 4 * 4, minute=0, second=0, microsecond=0)


def _rc1e(e, now):
    ev = [e.evidence("latest_forecast, registration, calendar")]
    aff = "range forecasts that know the 2027 release calendar"
    if e.doc is None or e.state in ("undated", "future"):
        return _check("range-rc1e", "range forecasts with calendar (RC1E)", "unknown", e.why(), affected=aff,
                      action="open the Range forecasts runs in GitHub Actions", evidence=ev)
    if _d(e.doc, "registration", "ok") is not True:
        return _check("range-rc1e", "range forecasts with calendar (RC1E)", "stopped", f"registration refused: {_d(e.doc, 'registration', 'reason')}",
                      affected=aff, action="its code and registration disagree; do not bypass", evidence=ev)
    last = None
    try:
        last = dt.datetime.strptime(str(e.doc.get("latest_forecast"))[-14:], "%Y%m%dT%H%MZ").replace(tzinfo=UTC)
    except ValueError:
        pass
    due = due_decision(now)
    end = instant(_d(e.doc, "calendar", "forecastable_until_utc"))
    if last is None or last < due:
        return _check("range-rc1e", "range forecasts with calendar (RC1E)", "stopped" if last is None or (due - last).total_seconds() >= 8 * HOUR
                      else "degraded", f"newest forecast is for {iso(last)}; {iso(due)} was due", since=last, last=last, affected=aff,
                      action="open the Range forecasts runs; if it abstained, the calendar has expired", evidence=ev)
    if end is None or end <= now:
        return _check("range-rc1e", "range forecasts with calendar (RC1E)", "stopped", "its release calendar has expired", since=end, last=last,
                      affected=aff, action="re-verify the release calendar", evidence=ev)
    return _check("range-rc1e", "range forecasts with calendar (RC1E)", "ok", f"newest forecast is for {iso(last)}", last=last, affected=aff, evidence=ev)


def _calendar(text, now):
    path = "calendars/current_calendar.json"
    ev = [{"path": path, "field": "retrieved_utc", "generated_utc": None, "age_min": None, "state": "declared"}]
    aff, act = "RC1E abstains and print windows are unknown once it expires", "re-verify every row against the publishers' pages, then re-date it"
    try:
        got = instant(json.loads(text).get("retrieved_utc"))
    except (ValueError, TypeError, AttributeError):
        got = None
    if got is None or (got - now).total_seconds() > SKEW:
        return _check("release-calendar", "release calendar", "unknown", f"{path} has no usable retrieval time", kind="deadline",
                      affected=aff, action=act, evidence=ev)
    end = got + dt.timedelta(days=CALENDAR_MAX_AGE_D)
    days = (end - now).total_seconds() / 86400
    st = "stopped" if days <= 0 else "degraded" if days <= CALENDAR_WARN_D else "ok"
    return _check("release-calendar", "release calendar", st, f"{'expired' if days <= 0 else 'usable until'} {iso(end)}", since=end if days <= 0 else None,
                  last=got, kind="deadline", affected=aff, action=act if st != "ok" else "", evidence=ev)


def _study(m, key, spec, block, now):
    """One market-study program. A trailing run of misses is a stop; a success after them is a recovery whose old misses
    stay in the 24 h count until they age out."""
    title, step, limit = spec
    cid, ev = f"study-{key.replace('_', '-')}", [m.evidence(f"{block}.{key}")]
    act = "open the Market studies runs in GitHub Actions and read the first failed step"
    aff = f"the {title}'s record; a missed opportunity is never filled in later"
    x = _d(m.doc, block, key)
    if m.state != "fresh":
        return _check(cid, title, "unknown", m.why(), affected=aff, action=act, evidence=ev)
    if m.doc.get("integrity") != "ok":
        return _check(cid, title, "stopped", f"study records: integrity {m.doc.get('integrity')!r}", affected=aff,
                      action="treat the studies as unavailable until it is explained", evidence=ev)
    due, good, miss = _num(_d(x, "due")), _num(_d(x, "successful")), _num(_d(x, "active_consecutive_misses"))
    if due is None or good is None or miss is None:
        return _check(cid, title, "unknown", "not reported" if x is None else "its counts are missing", affected=aff, action=act, evidence=ev)
    last = instant(_d(x, "last_success_ms"))
    slots = [o for o in (x.get("opportunities") or []) if isinstance(o, dict) and _num(o.get("slot"))]
    trail = []
    for o in reversed(slots):
        if o.get("state") == "ok":
            break
        trail.append(o["slot"])
    since = instant(min(trail)) if trail and miss else (last if miss else None)
    pend = _num(x.get("pending_successful")) or 0
    roll = {"due": due, "successful": good, "coverage": None if not due else round(good / due, 4), "newer_successes": pend}
    if m.doc.get("paused") is True:
        return _check(cid, title, "degraded", "paused by the operator", affected=aff, evidence=ev, rolling=roll, owner="operator")
    if miss >= limit or (due >= limit and good == 0 and pend == 0):
        note = f"{miss:.0f} opportunities in a row missed" + ("" if since is None or not trail or len(trail) < len(slots) else ", at least")
        return _check(cid, title, "stopped", note, since=since, last=last, affected=aff, action=act, evidence=ev, rolling=roll)
    if miss:
        return _check(cid, title, "degraded", f"the last {miss:.0f} missed", since=since, last=last, affected=aff, action="watch the next opportunity",
                      evidence=ev, rolling=roll)
    if roll["coverage"] is not None and roll["coverage"] < ROLLING_MIN:
        misses = [o["slot"] for o in slots if o.get("state") != "ok"]
        clear = iso(instant(max(misses) + 86_400_000)) if misses else None
        return _check(cid, title, "recovering", f"running again; {good:.0f} of {due:.0f} in the last 24 h, older misses remain"
                      + (f" until {clear}" if clear else ""), last=last, affected=aff, evidence=ev, rolling=roll)
    return _check(cid, title, "ok", f"{good:.0f} of {due:.0f} in the last 24 h", last=last, affected=aff, evidence=ev, rolling=roll)


def _legacy_state(m):
    x = _d(m.doc, "studies", "state")
    miss = _num(_d(x, "active_consecutive_misses"))
    st = "unknown" if m.state != "fresh" or miss is None else "stopped" if miss else "ok"
    return _check("study-state-v1", "state v1 (legacy)", st, "superseded by state v2; its misses are excused only for hours in which v2 made an "
                  "eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h", kind="legacy", evidence=[m.evidence("studies.state")],
                  affected="nothing current: v1 is a retained sensitivity record", rolling=None if x is None else
                  {"due": _num(x.get("due")), "successful": _num(x.get("successful")), "coverage": _num(x.get("coverage"))})


def _jsonl(text):
    out = []
    for ln in (text or "").splitlines():
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if isinstance(r, dict):
            out.append(r)
    return out


def _b1(b, reg_text, pub_text, now):
    """The B1 companion judged against RC1D's own publications: a decision is due once RC1D's forecast was confirmed."""
    ev = [b.evidence("integrity"), {"path": "streams/rc1d-b1/registry.jsonl", "field": "4h rows", "generated_utc": None, "age_min": None,
                                    "state": "missing" if reg_text is None else "fresh"}]
    aff, act = "whether implied volatility adds to the range forecast; a late companion is never registered", "open the Range forecasts and Research streams runs in GitHub Actions and compare their start times"
    if reg_text is None or pub_text is None:
        return _check("b1-companion", "B1 companion benchmark", "unknown", "its registry or the range publication log could not be read", affected=aff, action=act, evidence=ev)
    if b.doc is not None and _d(b.doc, "integrity", "ok") is not True:
        return _check("b1-companion", "B1 companion benchmark", "stopped", "record integrity failure", affected=aff,
                      action="treat the comparison as unavailable until it is explained", evidence=ev)
    lo, hi = now - dt.timedelta(hours=25, minutes=15), now - dt.timedelta(minutes=75)
    due = sorted({instant(str(r.get("attempt", "")).split("#")[0]) for r in _jsonl(pub_text) if r.get("eligible")} - {None})
    due = [d for d in due if lo <= d <= hi]
    frozen = {instant(r.get("decision_utc")) for r in _jsonl(reg_text) if r.get("horizon") == "4h"}
    got = [d for d in due if d in frozen]
    last = max((d for d in frozen if d), default=None)
    roll = {"due": len(due), "successful": len(got), "coverage": round(len(got) / len(due), 4) if due else None}
    trail = 0
    for d in reversed(due):
        if d in frozen:
            break
        trail += 1
    if not due:
        return _check("b1-companion", "B1 companion benchmark", "unknown", "no confirmed range decision in the last 24 h", last=last, affected=aff, action=act, evidence=ev, rolling=roll)
    st = "stopped" if trail >= 2 else "degraded" if trail or roll["coverage"] < ROLLING_MIN else "ok"
    if st == "degraded" and not trail:
        st = "recovering"
    return _check("b1-companion", "B1 companion benchmark", st, f"{len(got)} of {len(due)} decisions registered in time in 24 h",
                  since=due[len(due) - trail] if trail else None, last=last, affected=aff, action=act if st in ("stopped", "degraded") else "", evidence=ev, rolling=roll)


def _ps1(h, p, now):
    ev, dec = [h.evidence("decisions.ps1"), p.evidence("integrity")], _d(h.doc, "decisions", "ps1")
    aff, act = "the paper sizing experiment", "open the Research streams runs in GitHub Actions"
    if h.state != "fresh" or not isinstance(dec, dict) or not dec:
        return _check("ps1", "paper sizing (PS1)", "unknown", h.why() or "no decisions reported", affected=aff, action=act, evidence=ev)
    if p.doc is not None and _d(p.doc, "integrity", "ok") is not True:
        return _check("ps1", "paper sizing (PS1)", "stopped", "record integrity failure", affected=aff, action="treat it as unavailable until it is explained", evidence=ev)
    rows = sorted((t, str(v)) for t, v in ((instant(k), v) for k, v in dec.items()) if t and t <= due_decision(now, 90 * MIN))
    day = [(t, v.startswith(("executed", "no-rebalance"))) for t, v in rows if (now - t).total_seconds() <= 26 * HOUR]
    trail = 0
    for _, ok in reversed(day):
        if ok:
            break
        trail += 1
    good = sum(ok for _, ok in day)
    last = max((t for t, v in rows if v.startswith("executed")), default=None)
    st = "unknown" if not day else "stopped" if trail >= 2 else "degraded" if trail else "ok"
    return _check("ps1", "paper sizing (PS1)", st, f"{good} of {len(day)} decisions handled in 24 h", since=day[len(day) - trail][0] if trail else None,
                  last=last, affected=aff, action=act if st in ("stopped", "unknown", "degraded") else "", evidence=ev,
                  rolling={"due": len(day), "successful": good, "coverage": round(good / len(day), 4) if day else None})


def _integrity(h, now):
    bad = _d(h.doc, "integrity", "malformed_lines")
    ev = [h.evidence("integrity.malformed_lines")]
    if h.state != "fresh" or not isinstance(bad, (dict, list)):
        return _check("record-integrity", "stored records", "unknown", h.why() or "no integrity record", affected="any figure read from the store", evidence=ev,
                      action="run health.py by hand")
    return _check("record-integrity", "stored records", "stopped" if bad else "ok", f"malformed lines in {', '.join(map(str, bad))[:120]}" if bad else "no malformed lines",
                  affected="any figure read from the named files", action="find the writer; never edit the file" if bad else "", evidence=ev)


# --------------------------------------------------------------------------------------------------- evaluation
def evaluate(load, now, arrivals=None) -> dict:
    """load(path) -> text or None (never raises). now: an aware datetime. arrivals: the timer's last arrival when the
    caller read it from GitHub itself. One line per service; the headline is the worst of them."""
    now = now.astimezone(UTC)

    def get(path):
        try:
            t = load(path)
        except Exception:                                                        # noqa: BLE001 - a failed read is 'missing'
            return None
        return t.decode("utf-8", "replace") if isinstance(t, bytes) else t

    R = {k: Report(k, p, a, get(p), now) for k, (p, a) in REPORTS.items()}
    checks = [_collector(R["health"], now), _timer(R["health"], now, arrivals), _token(get("docs/acceptance/timer.json"), now),
              _monitors(R["health"], now), _range(R["range"], now), _scoring(R["range"], now), _rc1e(R["rc1e"], now),
              _calendar(get("calendars/current_calendar.json"), now)]
    checks += [_study(R["studies"], k, v, "studies", now) for k, v in PROGRAMS.items()]
    checks += [_study(R["studies"], k, v, "pilots", now) for k, v in PILOTS.items()]
    checks += [_b1(R["b1"], get("streams/rc1d-b1/registry.jsonl"), get("state/range_publications.jsonl"), now),
               _ps1(R["health"], R["ps1"], now), _integrity(R["health"], now), _legacy_state(R["studies"])]
    main = sorted((c for c in checks if c["kind"] != "legacy"), key=lambda c: ORDER[c["state"]])
    worst = main[0]["state"]
    n = {s: sum(c["state"] == s for c in main) for s in ORDER}
    head = ("All services verified running." if worst == "ok" else
            "; ".join(f"{n[s]} {s}" for s in ORDER if n[s] and s != "ok") + f"; {n['ok']} verified running.")
    return {"schema": SCHEMA, "version": VERSION, "generated_utc": iso(now), "headline": worst, "summary": head, "counts": n,
            "checks": checks, "reports": {k: r.evidence() for k, r in R.items()},
            "rule": "stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never "
                    "healthy; legacy is listed apart; missed opportunities stay missed"}


def lines(doc, fmt=iso) -> list:
    """What needs attention, one plain sentence each, worst first. `fmt` renders a UTC instant for the reader."""
    out = []
    for c in sorted((c for c in doc["checks"] if c["kind"] != "legacy" and c["state"] != "ok"), key=lambda c: ORDER[c["state"]]):
        since = instant(c["since_utc"])
        s = f"{c['title']}: {c['state'].upper()}" + (f" since {fmt(since)}" if since else "") + f" - {c['detail']}."
        if c["action"]:
            s += f" Next ({c['owner']}): {c['action']}."
        out.append(s)
    return out


def markdown(doc) -> str:
    L = ["# Service status", "", f"Generated {doc['generated_utc']} by {doc['version']}. {doc['summary']}", "", doc["rule"].capitalize() + ".", "",
         "| Service | State | Since | Last success | Last 24 h | Detail | Next action |", "|---|---|---|---|---|---|---|"]
    for c in sorted(doc["checks"], key=lambda c: (c["kind"] == "legacy", ORDER[c["state"]])):
        r = c["rolling_24h"] or {}
        share = "" if r.get("due") is None else f"{r.get('successful')}/{r.get('due')}"
        L.append(f"| {c['title']} | {c['state']} | {c['since_utc'] or ''} | {c['last_success_utc'] or ''} | {share} | {c['detail']} | "
                 + (f"{c['owner']}: {c['action']}" if c["action"] else "") + " |")
    if doc.get("budgets"):
        L += ["", "## What each registered review still needs", "", "| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |", "|---|---:|---|---|---:|---|"]
        for b in doc["budgets"]:
            L.append(f"| {b['program']} | {b['achieved']}/{b['elapsed']} | {b['need_text']} | {b['review_utc'] or 'no date'} | "
                     f"{'' if b['affordable_misses'] is None else b['affordable_misses']} | {b['state']} |")
        L += ["", "Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target."]
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------------------------------- incidents
FAILING = ("stopped", "unknown")


def lifecycle(incidents: dict, doc: dict, now) -> tuple:
    """(open incidents, operations). Pure. incidents: {check id: record}. Operations: open, escalate, recover."""
    now, out, ops = now.astimezone(UTC), json.loads(json.dumps(incidents)), []
    for c in doc["checks"]:
        if c["kind"] == "legacy":
            continue
        k, i = c["id"], out.get(c["id"])
        if c["state"] in FAILING:
            first = instant(c["since_utc"]) or now
            if i is None:
                i = out[k] = {"check": k, "title": c["title"], "first_failure_utc": iso(min(first, now)), "detected_utc": iso(now), "level": 0,
                              "state": c["state"], "acknowledged": None, "good_since_utc": None}
                ops.append({"op": "open", "check": k, "incident": i, "service": c})
                # an outage found late is told once, at the age it already has, not once per level it has passed
                i["level"] = _level(i, now)
                continue
            i["good_since_utc"] = None
            lv = _level(i, now)
            worse = i["state"] == "unknown" and c["state"] == "stopped"
            i["state"] = c["state"]
            if (lv > i["level"] and not i["acknowledged"]) or worse:
                i["level"] = max(lv, i["level"])
                ops.append({"op": "escalate", "check": k, "incident": i, "service": c})
        elif i is not None:
            # degraded or recovering: the newest opportunity worked, or the deadline is only near. Two such looks close it.
            good = instant(i.get("good_since_utc"))
            last = instant(c["last_success_utc"])
            newer = c["kind"] in ("deadline", "monitoring") or last is None or last >= instant(i["first_failure_utc"])
            if not newer:
                continue
            if good is None:
                i["good_since_utc"] = iso(now)
            elif (now - good).total_seconds() >= MIN_RECOVERY:
                i["recovered_utc"] = iso(good)
                ops.append({"op": "recover", "check": k, "incident": i, "service": c})
                del out[k]
    return out, ops


def _level(i, now):
    age = (now - instant(i["first_failure_utc"])).total_seconds() / 3600
    return sum(1 for h in ESCALATE_H if age >= h) - 1


def message(op) -> tuple:
    """(title, body) of one operation in plain words."""
    i, c = op["incident"], op["service"]
    if op["op"] == "recover":
        return f"{i['title']} is running again", (f"Verified at two checks. Down from {i['first_failure_utc']} to about {i['recovered_utc']}. "
                                                   f"Opportunities missed in between stay missed. Now: {c['detail']}.")
    body = (f"**{c['state'].upper()}** since {i['first_failure_utc']}: {c['detail']}.\n\nAffected: {c['affected']}.\n\nLast success: "
            f"{c['last_success_utc'] or 'none on record'}.\n\nNext ({c['owner']}): {c['action']}.\n\nEvidence: "
            + "; ".join(f"`{e['path']}` {e['field']} ({e['state']}, written {e['generated_utc'] or 'n/a'})" for e in c["evidence"]))
    return f"{i['title']}: {c['state']}", body


MARK = "<!-- desk-incident "


class Issues:
    """GitHub issues of this repository as the incident store: one open issue per incident, its record in the body. The
    owner acknowledges with the label `acknowledged` or a comment beginning `ack`."""

    def __init__(self, repo, token, live=False, opener=None):
        self.repo, self.token, self.live, self.opener, self.planned = repo, token, live, opener or urllib.request.urlopen, []

    def _call(self, method, path, body=None):
        if method != "GET" and not self.live:
            self.planned.append({"method": method, "path": path, "body": body})
            return {"number": None}
        req = urllib.request.Request(f"https://api.github.com/repos/{self.repo}{path}", method=method,
                                     data=None if body is None else json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {self.token}", "Accept": "application/vnd.github+json"})
        with self.opener(req, timeout=20) as r:
            return json.loads(r.read().decode() or "null")

    def load(self) -> dict:
        out = {}
        for it in self._call("GET", "/issues?state=open&labels=desk-incident&per_page=100") or []:
            body = it.get("body") or ""
            if MARK not in body or it.get("pull_request"):
                continue
            try:
                rec = json.loads(body.split(MARK, 1)[1].split(" -->", 1)[0])
            except ValueError:
                continue
            rec["issue"] = it.get("number")
            if not rec.get("acknowledged"):
                who = next(({"by": "label", "at": it.get("updated_at")} for x in it.get("labels") or [] if x.get("name") == "acknowledged"), None)
                if who is None and it.get("comments"):
                    for cm in self._call("GET", f"/issues/{it['number']}/comments?per_page=100") or []:
                        if cm.get("author_association") == "OWNER" and str(cm.get("body", "")).strip().lower().startswith("ack"):
                            who = {"by": "comment", "at": cm.get("created_at")}
                rec["acknowledged"] = who
            # two open issues for one service: the older one is the incident
            if rec["check"] not in out or (rec["issue"] or 0) < (out[rec["check"]]["issue"] or 0):
                out[rec["check"]] = rec
        return out

    def _body(self, text, rec):
        return f"{text}\n\nAcknowledge: add the label `acknowledged` or comment `ack`. It closes itself after a verified recovery.\n\n{MARK}{json.dumps(rec, sort_keys=True)} -->"

    def apply(self, before, after, ops):
        done = set()
        for op in ops:
            title, text = message(op)
            rec, n = op["incident"], op["incident"].get("issue")
            done.add(op["check"])
            if op["op"] == "open":
                self._call("POST", "/issues", {"title": f"[desk] {title}", "body": self._body(text, rec), "labels": ["desk-incident"]})
                continue
            if op["op"] == "escalate":
                self._call("POST", f"/issues/{n}/comments", {"body": text})
                self._call("PATCH", f"/issues/{n}", {"body": self._body(text, rec)})
            else:
                self._call("POST", f"/issues/{n}/comments", {"body": f"{title}. {text}"})
                self._call("PATCH", f"/issues/{n}", {"state": "closed", "state_reason": "completed"})
        for k, rec in after.items():                      # quiet changes of the record (a first good look) are kept too
            if k not in done and rec != before.get(k):
                self._call("PATCH", f"/issues/{rec.get('issue')}", {"body": self._body(f"Tracked since {rec['first_failure_utc']}.", rec)})


def notify(doc, store, now) -> list:
    before = store.load()
    after, ops = lifecycle(before, doc, now)
    store.apply(before, after, ops)
    return ops


# --------------------------------------------------------------------------------------------------------- CLI
def _local(base):
    base = Path(base)

    def load(path):
        p = base / path
        return p.read_text(encoding="utf-8") if p.is_file() else None
    return load


def main(argv) -> int:
    base = Path(os.environ.get("OUT_DIR", Path(__file__).resolve().parent))
    now = dt.datetime.now(UTC)
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    arrivals = None
    if "--notify" in argv and token and repo:
        import health
        try:
            runs = health._get(f"https://api.github.com/repos/{repo}/actions/workflows/recovery.yml/runs?per_page=30&event=workflow_dispatch",
                               token, urllib.request.urlopen).get("workflow_runs", [])
            arrivals = health.external_timer(runs, now, hours=3)["last_arrival_utc"]
        except Exception as exc:                                                 # noqa: BLE001 - said, and the report's own value is used
            print(f"::warning title=Service status::timer arrivals not read directly ({type(exc).__name__})")
    doc = evaluate(_local(base), now, arrivals)
    if "--write" in argv:
        try:
            from research_tools import coverage_budget as B
            doc["budgets"] = B.budgets(base, now)
        except Exception as exc:                                                 # noqa: BLE001 - the summary never depends on it
            doc["budgets_error"] = f"{type(exc).__name__}: {exc}"[:200]
        (base / "reports").mkdir(exist_ok=True)
        (base / "reports/service_status.json").write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
        (base / "reports/service_status.md").write_text(markdown(doc))
    print(doc["summary"])
    for s in lines(doc):
        print("- " + s)
    if "--notify" in argv:
        live = os.environ.get("SERVICE_NOTIFY") == "live"
        if not (token and repo):
            print("notifications: no token or repository; nothing planned")
            return 0
        store = Issues(repo, token, live)
        try:
            ops = notify(doc, store, now)
        except (urllib.error.URLError, OSError, ValueError, KeyError) as exc:
            print(f"::error title=Incident notification failed::{type(exc).__name__}: {str(exc)[:200]}")
            return 1
        print(f"notifications ({'live' if live else 'dry run'}): {len(ops)} operation(s)")
        for op in ops:
            print(f"  {op['op']} {op['check']}: {message(op)[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
