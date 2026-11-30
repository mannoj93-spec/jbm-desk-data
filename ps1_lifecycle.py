#!/usr/bin/env python3
"""ps1_lifecycle - an external reconciler for the PS1 paper stream's lifecycle (repo 2.31.0; Nov 29 2026 review C).

Why it exists and why it is outside desk/. desk/paper_ps1.py and desk/stream_util.py sit inside the market studies'
frozen identity (research_tools/market_studies/core.py hashes desk/*.py); editing them would restart those studies'
clocks. This module reads the same ledger and writes through the same append-only helper, and changes neither.

The defect, reproduced on streams/ps1/lifecycle.jsonl. On Nov 6 2026 the job appended a resume effective
16:24:05.776Z (the first verified fill after the Nov 1 job pause), and then a second job pause effective 13:30:00Z
(six expired decisions ending 12:00Z) - recorded after the resume, effective before it. stream_util.lifecycle_state
replays in file order, so the stream read 'paused'. On every later pass paper_ps1.reconcile found the same 16:24 fill
"after" the 13:30 pause and asked for the identical resume row; the append's de-duplication key (key, from, state,
t_ms) matched the Nov 6 row, nothing was written, and the ledger and report stayed paused while 135 paper fills
executed (Nov 6 - Nov 30, about 12:30 PM ET).

What this module does.
  replay(rows)   effective-time replay with explicit bindings: every event keeps its effective time (t_ms, or a
                 correction's effective_ms) and its recorded position (append order, and recorded_ms when stated).
                 A pause while already paused is absorbed into the pause in effect (it is not a second state); a
                 resume binds to the specific pause in effect at its effective time; an operator pause is ended only
                 by an operator resume; termination and archiving are final. Out-of-order rows are reported.
  plan(base)     compares that replay with the frozen file-order state and, when they differ only because a job
                 resume was lost to a later-recorded, earlier-effective job pause, proposes ONE correction row: the
                 same paused -> active transition, by the job, bound to the pause it ends ('binds_pause'), carrying
                 its effective time (effective_ms) and the time it is recorded (t_ms = recorded_ms).
  apply(base)    appends that row through stream_util.transition, re-reads the ledger, and returns success only if
                 the durable file-order state now equals the replayed state (it raises otherwise). Idempotent: a
                 correction already present is not appended again, so a retry or a second process changes nothing.

Never: an operator pause, a termination or an archived stream is never resumed; a pause is never removed or edited
(prior rows are preserved byte for byte); no fill, return or cost is recomputed - the paper ledger is untouched.

    python ps1_lifecycle.py            # check: print the replay and any proposed correction (read-only), exit 0
    python ps1_lifecycle.py --apply    # append the correction if one is proposed; exit 1 if it does not hold
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
for p in (str(ROOT_DIR), str(ROOT_DIR / "desk")):
    if p not in sys.path:
        sys.path.insert(0, p)

import stream_util as U  # noqa: E402

VERSION = "ps1-lifecycle-1.0.0"
STREAM = "streams/ps1"
REASON = "reconciliation: resume bound to the pause in effect at its effective time"


def _key():
    """The PS1 protocol key, read from the frozen protocol file without importing the job's runtime."""
    import hashlib
    return hashlib.sha256((ROOT_DIR / "desk/research/ps1/protocol.json").read_bytes()).hexdigest()


def _eff(r: dict) -> int:
    v = r.get("effective_ms", r.get("t_ms"))
    return int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0


def replay(rows: list) -> dict:
    """Effective-time replay of one key's lifecycle rows (file order is the tie-break). Returns the state, the
    events with their bindings, and the out-of-order rows."""
    ev = [dict(r, _pos=i) for i, r in enumerate(rows)]
    order = sorted(ev, key=lambda r: (_eff(r), r["_pos"]))
    state, pause, events, out_of_order = "proposed", None, [], []
    last_eff = None
    for r in ev:                                                        # recorded after a later-effective event?
        if last_eff is not None and _eff(r) < last_eff:
            out_of_order.append({"pos": r["_pos"], "state": r.get("state"), "effective_ms": _eff(r),
                                 "recorded_after_effective_ms": last_eff})
        last_eff = max(last_eff or _eff(r), _eff(r))
    for r in order:
        new, by = r.get("state"), r.get("by")
        e = {"pos": r["_pos"], "state": new, "by": by, "effective": U.iso_ms(_eff(r)), "applied": True}
        if state in ("terminated", "archived"):
            e.update(applied=new == "archived" and state == "terminated", note="terminal state")
            if e["applied"]:
                state = new
        elif new == "paused":
            if state == "paused":
                e.update(applied=False, note=f"absorbed: already paused since {pause['effective']} (by {pause['by']})")
                if by == "operator" and pause["by"] != "operator":
                    pause = dict(pause, by="operator", escalated_at=e["effective"])   # an operator pause outranks
                    e["note"] += "; the operator's pause now holds it"
            else:
                pause, state = {"pos": r["_pos"], "by": by, "effective": e["effective"]}, "paused"
        elif new == "active" and state == "paused":
            if pause["by"] == "operator" and by != "operator":
                e.update(applied=False, note="refused: a job cannot end an operator pause")
            else:
                e["resumes_pause"] = pause
                state, pause = "active", None
        elif new in U.TRANSITIONS.get(state, set()):
            state = new
            if new == "active":
                pause = None
        elif new == state:
            e.update(applied=False, note="unchanged")
        else:
            e.update(applied=False, note=f"{state} -> {new} not allowed")
        events.append(e)
    return {"state": state, "pause": pause, "events": events, "out_of_order": out_of_order}


def plan(base=ROOT_DIR, key: str | None = None) -> dict:
    """The replay beside the frozen file-order state, and the one correction row this module would append."""
    key = key or _key()
    rows = U.lifecycle_rows(base, STREAM, key)
    frozen = U.lifecycle_state(base, STREAM, key)
    rp = replay(rows)
    out = {"version": VERSION, "key": key, "file_order_state": frozen, "replayed_state": rp["state"],
           "out_of_order": rp["out_of_order"], "events": rp["events"], "correction": None}
    if frozen == rp["state"]:
        out["finding"] = "consistent"
        return out
    if any(r.get("reason") == REASON for r in rows):
        out["finding"] = "a reconciliation is already recorded but the states still differ - review needed"
        return out
    resumes = [e for e in rp["events"] if e.get("resumes_pause") is not None]
    last = rows[-1] if rows else {}
    if (frozen == "paused" and rp["state"] == "active" and last.get("by") == "job" and resumes
            and resumes[-1]["by"] == "job" and resumes[-1]["resumes_pause"]["by"] == "job"):
        r = resumes[-1]
        src = rows[r["pos"]]
        out["finding"] = ("a job resume was lost: a job pause recorded after it has an earlier effective time, and "
                          "the identical resume row could not be appended again (same de-duplication key)")
        out["correction"] = {"state": "active", "by": "job", "reason": REASON, "effective_ms": src["t_ms"],
                             "binds_pause": {"pos": r["resumes_pause"]["pos"],
                                             "effective": r["resumes_pause"]["effective"]},
                             "binds_resume": {"pos": r["pos"], "effective": r["effective"]},
                             "absorbed": [e["pos"] for e in rp["events"] if str(e.get("note", "")).startswith("absorbed")],
                             "reconciler": VERSION}
        return out
    out["finding"] = (f"file order says {frozen}, effective-time replay says {rp['state']}: not a pattern this "
                      "reconciler corrects (operator pauses, terminations and other cases are left for review)")
    return out


def apply(base=ROOT_DIR, key: str | None = None, clock=U.clock_ms) -> dict:
    """Append the planned correction (if any) and confirm the durable state. Raises RuntimeError when the
    resulting file-order state does not equal the replayed state."""
    p = plan(base, key)
    if p["correction"] is None:
        return dict(p, applied=False)
    c = dict(p["correction"])
    recorded = clock()
    row = U.transition(base, STREAM, p["key"], c.pop("state"), by=c.pop("by"), reason=c.pop("reason"),
                       t_ms=recorded, recorded_ms=recorded, **c)
    again = U.lifecycle_state(base, STREAM, p["key"])
    if again != p["replayed_state"]:
        raise RuntimeError(f"correction appended but the ledger reads {again}, not {p['replayed_state']}")
    return dict(p, applied=True, row=row, durable_state=again)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--base", default=str(ROOT_DIR))
    a = ap.parse_args(argv)
    try:
        out = apply(Path(a.base)) if a.apply else plan(Path(a.base))
    except RuntimeError as exc:
        print(json.dumps({"version": VERSION, "error": str(exc)}))
        return 1
    print(json.dumps({k: v for k, v in out.items() if k != "events"}, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
