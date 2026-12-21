"""rehearse_month_boundary - run every production test gate against next month's files (repo 2.32.1). Read-only for the
checkout: it works in a temporary copy. Offline.

Why. A production job that starts with tests stops when one of them fails. On Dec 1 2026 the range job wrote
December's refit file, two tests that pinned "the newest refit month" failed, and those tests were in the market
studies' start-up gate: no study step ran for three weeks. Everything had passed on the pull request, because the file
that broke it did not exist yet. This script makes that file first.

What it does. Copies the tracked files (hard links), adds the refit delta the range job will write on the 1st of the
next month (synthetic bars and DVOL to the month's end, through the job's own write_blob), a fit file and an
operations file for that month, checks that the history chain reaches the new month, then runs every test command the
production workflows run, read from the workflow files themselves.

    python scripts/rehearse_month_boundary.py            # all gates; exit 1 if any would fail next month
    python scripts/rehearse_month_boundary.py --list     # the commands found
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "month-rehearsal-1.0.0"
WORKFLOWS = ("market-studies.yml", "range.yml", "research-streams.yml")

_NEXT = '''
import sys, datetime as dt
sys.path.insert(0, "desk")
import range_job as J, range_model as R
month = sys.argv[1]
end = dt.datetime(int(month[:4]), int(month[5:]), 1, tzinfo=dt.timezone.utc)
bars, dvol, _ = J.history_chain(J.BASE)
b, r, out, dv = dict(bars[-1]), dict(dvol[-1]), [], []
t, u, h, h4 = R._t(b["open_utc"]), R._t(r["open_utc"]), dt.timedelta(hours=1), dt.timedelta(hours=4)
while t + h4 < end:
    t += h4
    out.append(dict(b, open_utc=R._iso(t), close_utc=R._iso(t + h4), available_at_utc=R._iso(t + h4)))
while u + h < end:
    u += h
    dv.append(dict(r, open_utc=R._iso(u), available_at_utc=R._iso(u + h)))
J.write_blob(J.BASE, J.INPUTS + "/refit" if isinstance(J.INPUTS, str) else str(J.INPUTS / "refit"),
             {"month": month, "bars": out, "dvol": dv})
last = J.history_chain(J.BASE)[0][-1]["open_utc"]
assert R._t(last) + h4 == end, last
print(last)
'''


def commands(root: Path = ROOT) -> list[tuple[str, str, list[str]]]:
    """[(workflow, folder, argv)] - every test command the production jobs run before their work, as written there."""
    out = []
    for wf in WORKFLOWS:
        text = (root / ".github/workflows" / wf).read_text()
        for m in re.finditer(r"python -m unittest ((?:regression\.[\w.]+ ?)+)", text):
            out.append((wf, ".", ["-m", "unittest", *m[1].split()]))
        for m in re.finditer(r"for t in ((?:test_\w+ ?)+); do", text):
            out += [(wf, "desk", [f"{t}.py"]) for t in m[1].split()]
        for m in re.finditer(r"python ((?:desk|regression)/test_\w+\.py)", text):
            out.append((wf, ".", [m[1]]))
    return out


def next_month(root: Path = ROOT) -> str:
    """The month after the newest one the range job has fitted."""
    y, m = map(int, max(p.stem for p in (root / "desk/fits").glob("20??-??.json")).split("-"))
    return f"{y + m // 12}-{m % 12 + 1:02d}"


def build(dest: Path, root: Path = ROOT) -> str:
    """The checkout as it will be on the 1st of the next month. Returns that month."""
    files = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=root,
                           capture_output=True, text=True, check=True).stdout.splitlines()
    for f in files:
        if not (root / f).is_file():
            continue
        d = dest / f
        d.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(root / f, d)
        except OSError:
            shutil.copy2(root / f, d)
    month = next_month(root)
    r = subprocess.run([sys.executable, "-c", _NEXT, month], cwd=dest, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"could not write the {month} refit file: {r.stderr.strip()[-400:]}")
    newest = max((dest / "desk/fits").glob("20??-??.json"))
    shutil.copyfile(newest, dest / f"desk/fits/{month}.json")
    ops = sorted((dest / "streams/ops").glob("stages-20??-??.jsonl"))
    if ops:
        shutil.copyfile(ops[-1], dest / f"streams/ops/stages-{month}.jsonl")
    return month


def rehearse(cmds=None, root: Path = ROOT, prepare=None) -> dict:
    """{"month", "results": [(workflow, command, returncode, tail)]}. `prepare(dest)` may add files (tests use it)."""
    cmds = commands(root) if cmds is None else cmds
    with tempfile.TemporaryDirectory(prefix="next-month-") as tmp:
        dest = Path(tmp)
        month = build(dest, root)
        if prepare:
            prepare(dest)
        out = []
        for wf, cwd, argv in cmds:
            r = subprocess.run([sys.executable, *argv], cwd=dest / cwd, capture_output=True, text=True,
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
            out.append((wf, " ".join(argv), r.returncode, (r.stdout + r.stderr).strip()[-1500:]))
    return {"month": month, "results": out}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    if ap.parse_args().list:
        for wf, cwd, argv in commands():
            print(f"{wf:22} {cwd:5} python {' '.join(argv)}")
        return 0
    res = rehearse()
    print(f"{VERSION}: production gates against {res['month']} files, {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ}")
    bad = 0
    for wf, cmd, rc, tail in res["results"]:
        print(f"{'ok  ' if rc == 0 else 'FAIL'} {wf} | {cmd[:110]}")
        if rc:
            bad += 1
            print("    " + tail.replace("\n", "\n    "))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
