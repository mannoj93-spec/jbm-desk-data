"""dir1_artifact - build, prove and rebuild DIR1's statistical arm (dir1-artifact-1.0.0, repo 2.34.0).

State of play. The prepared protocol names a statistical arm and no trained artifact exists: the repository holds the fitting
function, a validator and test fixtures, nothing fitted. This is the missing path, up to and not including registration. What it
writes is a CANDIDATE: it may be frozen into the protocol only by a reviewed registration, and building one says nothing about
how it predicts. No score, hit rate or comparison is computed here.

  build(store, start, cutoff)   panel rows every 15 minutes in [start, cutoff) whose required features the frozen panel calls ok; the
                                target is the protocol's own (sign of the 240-minute return from the first bar at or after decision +
                                deadline + delay); a row trains only if its target's last bar was available before the cutoff
  scaling                       mean and sd from training rows alone (panel.fit_transform, no clipping), then folded into the
                                coefficients, so the artifact takes raw features and directional.statistical_arm reads it as it is.
                                fit_logistic descends on raw units badly: a one-hour return in basis points is ~50 times the size of an
                                open-interest change in percent
  identity                      hashes of the training rows, targets, transform, protocol and code versions
  verify(bundle, store)         every leakage rule again, then a rebuild that must give the same bytes

    python -m research_tools.dir1_artifact build --start ISO --cutoff ISO --out FILE
    python -m research_tools.dir1_artifact verify FILE
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lab.data import Store                                # noqa: E402
from research_tools import directional as D               # noqa: E402
from research_tools import evidence_contract as E         # noqa: E402
from research_tools import panel as P                     # noqa: E402
from research_tools.research_api import validate_statistical_artifact    # noqa: E402

VERSION = "dir1-artifact-1.0.0"
MIN = 60_000
PROTOCOL = ROOT / "research/registrations/dir1-prepared/protocol.json"
FIT = {"l2": 1.0, "iters": 1500, "lr": 0.5}
MIN_ROWS = 500


def targets(bars, rows, proto) -> list:
    """The common target of every arm, with the instant its last bar was available. Never enters a feature."""
    lag = (proto["publication"]["deadline_s"] + proto["execution"]["delay_s"]) * 1000
    h, out = proto["horizon_min"], []
    for r in rows:
        t0 = math.ceil((r["t"] + lag) / MIN) * MIN
        a, b = bars.get(t0), bars.get(t0 + (h - 1) * MIN)
        ok = a is not None and b is not None
        out.append({"t": r["t"], "state": "ok" if ok else "incomplete", "label_bp": round(1e4 * math.log(b["c"] / a["o"]), 6) if ok else None,
                    "label_available": b["avail"] if ok else None, "from_t": t0, "to_t": t0 + h * MIN})
    return out


def training(store, start_ms, cutoff_ms, proto):
    feats = proto["inputs"]["required"]
    pn = P.build(store, start_ms, cutoff_ms)
    rows = [r for r in pn["rows"] if P.eligible(r, feats)[0]]
    lab = targets(store.bars("binance_klines_1m_BTCUSDT_perp"), rows, proto)
    keep = [(r, x) for r, x in zip(rows, lab) if x["state"] == "ok" and x["label_available"] < cutoff_ms]
    return [r for r, _ in keep], [x for _, x in keep], len(pn["rows"])


def build(store, start_ms, cutoff_ms, proto=None) -> dict:
    """store: a Store whose own cutoff is the training cutoff, so nothing later exists for it."""
    proto = proto or json.loads(PROTOCOL.read_text())
    if store.cutoff > cutoff_ms:
        raise ValueError("the store can see past the training cutoff")
    feats = list(proto["inputs"]["required"])
    rows, lab, scheduled = training(store, start_ms, cutoff_ms, proto)
    if len(rows) < MIN_ROWS:
        raise ValueError(f"{len(rows)} training rows; {MIN_ROWS} are the least this build accepts")
    tf = P.fit_transform(rows, feats, cutoff_ms, winsor=0.0)
    if any(not tf["params"][k] or not tf["params"][k]["sd"] for k in feats):
        raise ValueError("a feature does not vary over the training rows")
    z = [{"t": r["t"], "features": {k: (r["features"][k] - tf["params"][k]["mean"]) / tf["params"][k]["sd"] for k in feats}} for r in rows]
    fit = D.fit_logistic(z, lab, feats, cutoff_ms, **FIT)
    coef = [round(c / tf["params"][k]["sd"], 12) for c, k in zip(fit["coef"], feats)]
    icept = round(fit["intercept"] - sum(c * tf["params"][k]["mean"] / tf["params"][k]["sd"] for c, k in zip(fit["coef"], feats)), 12)
    data = [[r["t"], [r["features"][k] for k in feats], x["label_bp"], x["label_available"]] for r, x in zip(rows, lab)]
    art = {"schema": "directional-statistical/1", "features": feats, "coef": coef, "intercept": icept, "train_cutoff_utc": E.iso(E.epoch_ms(cutoff_ms)),
           "n_train": fit["n_train"], "training_rows_sha256": E.content_sha256(data)}
    art["sha256"] = E.content_sha256(art)
    out = {"schema": "dir1-statistical-candidate/1", "version": VERSION, "status": "candidate: not frozen, not registered, not evaluated",
           "model": f"DIR1-logit {art['sha256'][:12]}", "artifact": art, "standardized": {"coef": fit["coef"], "intercept": fit["intercept"]},
           "transform": tf, "fit": FIT, "window_utc": [E.iso(E.epoch_ms(start_ms)), E.iso(E.epoch_ms(cutoff_ms))],
           "rows": {"scheduled": scheduled, "used": len(rows), "last_row_utc": E.iso(E.epoch_ms(rows[-1]["t"])),
                    "last_target_available_utc": E.iso(E.epoch_ms(max(x["label_available"] for x in lab))),
                    "note": "15-minute rows with 4-hour targets overlap: this is not a count of independent observations"},
           "target": "sign of the 240-minute log return from the first bar at or after decision + deadline + delay (the protocol's common target)",
           "up_share": round(sum(x["label_bp"] > 0 for x in lab) / len(lab), 4), "panel": {"version": P.VERSION, "policy_sha256": P.policy_sha256()},
           "protocol_sha256": hashlib.sha256(PROTOCOL.read_bytes()).hexdigest()}
    out["sha256"] = E.content_sha256(out)
    return out


def problems(bundle) -> list:
    """Every rule that can be checked without the data."""
    if not isinstance(bundle, dict) or bundle.get("sha256") != E.content_sha256({k: v for k, v in bundle.items() if k != "sha256"}):
        return ["the bundle's hash does not match its content"]
    cut = E.instant(bundle["window_utc"][1])
    p = validate_statistical_artifact(bundle["artifact"], cut)
    if E.instant(bundle["rows"]["last_target_available_utc"]) >= cut:
        p.append("a training target became available at or after the cutoff")
    if bundle["transform"]["max_train_t"] is None or bundle["transform"]["max_train_t"] >= int(cut.timestamp() * 1000):
        p.append("the scaling was fitted on rows at or after the cutoff")
    if bundle["protocol_sha256"] != hashlib.sha256(PROTOCOL.read_bytes()).hexdigest():
        p.append("built for another version of the protocol")
    if bundle["panel"] != {"version": P.VERSION, "policy_sha256": P.policy_sha256()}:
        p.append("built on another panel")
    return p


def verify(bundle, store_at) -> list:
    """problems() plus a rebuild from the data. store_at(cutoff_ms) -> Store."""
    p = problems(bundle)
    if p:
        return p
    a, b = (int(E.instant(x).timestamp() * 1000) for x in bundle["window_utc"])
    again = build(store_at(b), a, b)
    return [] if again == bundle else ["a rebuild from the same data gives another bundle: " + ", ".join(k for k in bundle if again.get(k) != bundle[k])]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("build", "verify"))
    ap.add_argument("file", nargs="?")
    ap.add_argument("--start")
    ap.add_argument("--cutoff")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    ms = lambda x: int(E.instant(x).timestamp() * 1000)                                # noqa: E731
    if a.cmd == "build":
        c = build(Store(ROOT, cutoff=ms(a.cutoff)), ms(a.start), ms(a.cutoff))
        Path(a.out).write_text(json.dumps(c, indent=1, sort_keys=True) + "\n")
        print(json.dumps({k: c[k] for k in ("model", "status", "rows", "sha256")}, indent=1))
        return 0
    p = verify(json.loads(Path(a.file).read_text()), lambda c: Store(ROOT, cutoff=c))
    print("verified: rules hold and the rebuild is identical" if not p else "refused: " + "; ".join(p))
    return 1 if p else 0


if __name__ == "__main__":
    sys.exit(main())
