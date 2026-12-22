#!/usr/bin/env python3
"""companion_when_ready - run the B1 companion only when its RC1D forecast exists (repo 2.33.0).

The frozen job (desk/companion_job.py, companion-1.3.0) closes an opportunity for good the first time it looks and
finds no RC1D record: "a missed companion stays missed; retries add nothing". That rule is kept. But the streams run
and the range run share one queue, and when the streams run came first the job looked before RC1D had been written:
12 decisions from Nov 8 to Dec 21 2026 were closed that way although RC1D published on time minutes later.

So the look itself waits. While RC1D's forecast for this decision is not registered and could still come (up to
WAIT_MIN after the close), this prints the job's own machine-readable outcome, "expected", and leaves no record.
After that, or once RC1D is registered, it hands over to the frozen job unchanged. It computes nothing itself.
"""
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT / "desk"), str(ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

import companion_job as J      # noqa: E402
import stream_util as U        # noqa: E402

VERSION = "companion-when-ready-1.0.0"
WAIT_MIN = 60                  # RC1D was confirmed 18 min after the close (median) and 47 at the latest, Sep 26 - Dec 21 2026


def ready(base, now) -> tuple:
    """(run the job now?, why)."""
    d = U.boundary(now)
    missing = []
    for h in J.HORIZONS:
        try:
            U.rc1d_record(Path(base), f"{J.RC1D_PREFIX}{h}-{d:%Y%m%dT%H%MZ}")
        except (U.RecordUnavailable, OSError, ValueError):
            missing.append(h)
    if not missing:
        return True, "RC1D registered"
    if (now - d).total_seconds() >= WAIT_MIN * 60:
        return True, f"no RC1D forecast {WAIT_MIN} min after the close: the job records the miss"
    return False, f"RC1D not registered yet ({', '.join(missing)}): waiting, nothing recorded"


def main(argv, base=None, now=None) -> int:
    go, why = ready(base or J.BASE, now or dt.datetime.now(U.UTC))
    print(f"{VERSION}: {why}")
    if not go:
        return U.emit({"outcome": "waiting for the RC1D forecast", "class": "expected", "job": J.VERSION})
    return J.main(["companion_job.py", "forecast"])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
