#!/usr/bin/env python3
"""dir1_shadow - exercise DIR1's deterministic baseline end to end IN SHADOW on the collector's real data (repo
2.31.0; Nov 29 2026 review E). Nothing is registered, published to main or scored: the runner runs in fixture mode
(every record is stamped FIXTURE), publication goes to an in-memory FixtureMain, and the log lives in a temporary
folder unless --keep is given.

For each scheduled hourly decision it records, per arm, the opportunity's terminal state and the stage timings the
readiness record says are unmeasured: input availability (the oldest required feature's source age at the decision),
feature computation (the panel row's build time), inference (latency, attempts) and publication (time to an
admitted fixture copy). The clock starts at the decision instant and advances with real elapsed time, so the
latencies are this machine's real compute times; GitHub's queueing and push are not in them.

Arms: baseline (repository, deterministic) runs; statistical has no frozen artifact and frontier has no model
account, identity or transport - both are recorded as 'inputs-unavailable: arm not commissioned', never filled.

    python scripts/dir1_shadow.py --end 2026-11-30T13:00:00Z --hours 6
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from research_tools import dir1_runner as RN  # noqa: E402
from research_tools import directional as D  # noqa: E402
from research_tools import evidence_contract as E  # noqa: E402

VERSION = "dir1-shadow-1.0.0"
H = 3_600_000


class LiveClock:
    """Starts at the decision and advances with real elapsed time."""
    def __init__(self):
        self.t0_ms, self.m0 = 0, time.monotonic()

    def at(self, decision_ms):
        self.t0_ms, self.m0 = decision_ms, time.monotonic()

    def __call__(self):
        return E.iso(E.epoch_ms(self.t0_ms + int((time.monotonic() - self.m0) * 1000)))


def run(end_ms, hours, root):
    proto = json.loads((ROOT / "research/registrations/dir1-prepared/protocol.json").read_text())
    clock = LiveClock()
    pub = RN.FixtureMain(clock)
    runner = RN.DIR1Runner(proto, root, "fixture", {"baseline": RN.CallableAdapter("baseline", D.baseline_arm(proto))},
                           pub, pub, RN.PanelSource(ROOT), clock)
    rows = []
    for k in range(hours, 0, -1):
        d = end_ms - k * H
        clock.at(d)
        t = time.monotonic()
        out = runner.run(d)
        wall = round(time.monotonic() - t, 3)
        rec = {"decision_utc": E.iso(E.epoch_ms(d)), "wall_s": wall, "arms": {}}
        for arm, st in out.items():
            hist = runner.log.history(D.opp_id(proto, d, arm))
            ready = next((h["data"] for h in hist if h["state"] == "inputs-ready"), {})
            inf = next((h["data"] for h in hist if h["state"] in ("forecast", "abstention", "error", "timeout")), {})
            pubh = next((h for h in hist if h["state"] in ("published", "publish-late", "publish-failed")), None)
            unavailable = next((h["data"] for h in hist if h["state"] == "inputs-unavailable"), None)
            rec["arms"][arm] = {"state": st, "input_age_s": ready.get("input_age_s"), "panel_build_s": ready.get("build_s"),
                                "inference_latency_s": inf.get("latency_s"), "attempts": inf.get("n_attempts"),
                                "p_up": inf.get("p_up"),
                                "published_after_decision_s": None if not pubh else
                                round((E.instant(pubh["t"]).timestamp() * 1000 - d) / 1000, 3) if isinstance(pubh.get("t"), str) else None,
                                "unavailable": (unavailable or {}).get("reason") or (unavailable or {}).get("reasons")}
        rows.append(rec)
    acct = runner.accounting(end_ms - hours * H, end_ms)
    return {"version": VERSION, "runner": RN.VERSION, "protocol": proto["id"], "protocol_status": proto["status"],
            "mode": "fixture (shadow): nothing registered, published to main or scored", "decisions": rows,
            "accounting": acct}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--end", required=True)
    ap.add_argument("--hours", type=int, default=6)
    ap.add_argument("--keep", default=None, help="folder for the shadow log (default a temporary folder)")
    a = ap.parse_args(argv)
    end = int(E.instant(a.end).timestamp() * 1000) // H * H
    root = Path(a.keep) if a.keep else Path(tempfile.mkdtemp(prefix="dir1-shadow-"))
    print(json.dumps(run(end, a.hours, root), indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
