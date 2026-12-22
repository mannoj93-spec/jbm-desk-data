"""coverage_budget - what each registered review still needs, and how many further misses it can afford
(coverage-budget-1.0.0, repo 2.33.0). Read-only arithmetic over published counts: no target, clock or status changes here.

Cumulative research coverage is counted from a program's registered start to its registered review; it is not the
rolling 24-hour service coverage in service_status.py. A target that can no longer be met is called unreachable, in
those words, the day it happens - never a negative or shrinking estimate.

  slots(start, end, step)   grid times t = start + k*step with start <= t < end
  budget(...)               {state, needed, remaining, affordable_misses, ...}; states:
      reached               the count is met; the review waits for its date (or for the operator)
      reachable             enough opportunities remain
      unreachable           even a perfect record from here cannot meet it
      due                   the review date has passed and the count is met
      missed                the review date has passed and the count is not met
"""
from __future__ import annotations

import datetime as dt
import json
import math
from pathlib import Path

VERSION = "coverage-budget-1.0.0"
UTC = dt.timezone.utc
H, D = 3_600_000, 86_400_000


def slots(start_ms: int, end_ms: int, step_ms: int) -> int:
    return max(0, math.ceil((end_ms - start_ms) / step_ms))


def budget(program, start_ms, now_ms, review_ms, step_ms, achieved, elapsed, share=None, count=None, pending=0, note="") -> dict:
    """achieved: opportunities that count so far; elapsed: scheduled so far; share: of every scheduled opportunity up to
    the review; count: an absolute floor. With both, the larger need governs. review_ms None: no registered date."""
    if (share is None) == (count is None) and share is None:
        raise ValueError("a target is a share, a count, or both")
    if min(achieved, elapsed, pending) < 0 or achieved > elapsed:
        raise ValueError(f"{program}: impossible counts ({achieved} of {elapsed})")
    total = None if review_ms is None else max(elapsed, slots(start_ms, review_ms, step_ms))
    need = max([count or 0] + ([math.ceil(share * total - 1e-9)] if share is not None and total is not None else []))
    remaining = None if total is None else total - elapsed
    short = max(0, need - achieved)
    if review_ms is not None and now_ms >= review_ms:
        state = "due" if short == 0 else "missed"
    elif short == 0:
        state = "reached"
    elif remaining is None:
        state = "reachable"
    else:
        state = "reachable" if short <= remaining + pending else "unreachable"
    text = " and ".join(([f"{share:.0%} of {total}" + f" = {math.ceil(share * total - 1e-9)}"] if share is not None and total is not None else [])
                        + ([f"at least {count}"] if count is not None else []))
    return {"program": program, "achieved": achieved, "elapsed": elapsed, "scheduled_to_review": total, "needed": need, "need_text": text,
            "short": short, "remaining": remaining, "affordable_misses": None if remaining is None else remaining + pending - short,
            "review_utc": None if review_ms is None else dt.datetime.fromtimestamp(review_ms / 1000, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "state": state, "note": note, "version": VERSION}


def _json(base, path):
    p = Path(base) / path
    return json.loads(p.read_text()) if p.is_file() else None


def budgets(base, now) -> list:
    """Every program with a registered schedule. A missing report leaves its program out by name, never as a zero."""
    now_ms, out = int(now.timestamp() * 1000), []
    ms = _json(base, "reports/market_studies.json")
    if ms and ms.get("activation"):
        first, at = ms["activation"]["first_slot"], ms["generated_ms"]
        st = ms["studies"]
        t = st["turnover"]
        if t.get("launch_ms"):
            for days in (180, 365):
                out.append(budget(f"turnover, {days}-day review", first, now_ms, t["launch_ms"] + days * D, 4 * H, t["results"]["executed"], t["scheduled"],
                                  share=0.8 if days == 365 else None, count=841 if days == 365 else 421,
                                  note="support also needs the stressed interval, both volatilities and drawdown rules" if days == 365 else "descriptive only"))
        for k, step, block in (("range", 4 * H, 42), ("state", H, 168), ("paired", H // 4, 672)):
            s = st[k]
            if s.get("launch_ms"):
                out.append(budget({"range": "range calibration", "state": "state v1 (legacy)", "paired": "paired flow"}[k], first, now_ms, s["launch_ms"] + 180 * D, step,
                                  s["scored"], s["scheduled"], count=10 * block, pending=max(0, s["on_time_published"] - s["scored"]),
                                  note="a floor for an interval, not a coverage share"))
        del at
    mh = _json(base, "reports/market_study_health.json")
    p = (mh or {}).get("state_v2_progress")
    act = Path(base) / "streams/market-studies/state-v2/activation.jsonl"
    if p and act.is_file():
        a = json.loads(act.read_text().splitlines()[-1])
        first = a.get("data", a).get("first_slot")
        out.append(budget("state v2", first, now_ms, p["review_due_ms"], H, p["scored"], slots(first, mh["generated_ms"], H),
                          count=p["minimum_scored_for_interval"], note="a floor for an interval"))
    ps = _json(base, "reports/paper_ps1.json")
    if ps and ps.get("launch"):
        first = int(dt.datetime.fromisoformat(ps["launch"]["first_decision_utc"].replace("Z", "+00:00")).timestamp() * 1000)
        done = sum(v for k, v in ps["outcomes"].items() if k == "executed")
        out.append(budget("PS1 paper sizing, C2", first, now_ms, first + 365 * D, 4 * H, done, ps["scheduled_decisions"], share=0.8, count=841,
                          note="executed decisions only"))
    cb = _json(base, "reports/companion_b1.json")
    if cb:
        e = cb["evaluation"]["horizons"]["4h"]
        first = int(dt.datetime.fromisoformat(cb["evaluation"]["stream_start_decision_utc"].replace("Z", "+00:00")).timestamp() * 1000)
        out.append(budget("B1 companion, 4h interval", first, now_ms, None, 4 * H, e["paired"], e["rc1d_scored_since_start"], count=420, note="no registered review date"))
    return out
