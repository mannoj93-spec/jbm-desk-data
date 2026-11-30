"""candidate_skew_basis - ONE continuous candidate hypothesis, executable and frozen for review (candidate-skew-basis
0.1.0, repo 2.31.0; Nov 29 2026 review E). PREPARED, NOT REGISTERED, NOT LAUNCHED. No outcome on real data has been
computed or viewed with this module (docs/proposals/2026-11-30-candidate-skew-basis.md, variant log).

Hypothesis. When the 30-day 25-delta risk reversal moves over four hours in the same direction as the perpetual's
premium to spot (both say "demand for upside" or both say "demand for downside"), the next 24h BTC perp log return
leans the same way; when they disagree, it does not. Continuous form: x = d_rr25 (vol points per 4h) * sign(basis),
standardized with training-only parameters; outcome y = next-24h log return of the Binance perp close (mark not used).
Mechanism (a hypothesis, not evidence): options and perp demand agreeing is the cleaner signal of positioning pressure.

Frozen rules (SPEC, hashed): sources and maximum ages, alignment, abstentions, transforms, horizon, costs, benchmark,
dependence-aware splits, scheduled looks, multiplicity accounting, promotion and retirement. The functions are pure;
loading data is the caller's job and every input carries its own observation time.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import statistics

VERSION = "candidate-skew-basis-0.1.0"
SPEC = {
    "id": "C-SKEW-BASIS-1",
    "status": "prepared (not registered, not launched)",
    "instrument": "Binance USD-M BTCUSDT perpetual; Deribit BTC options",
    "decision": "every 4H close (00, 04, 08, 12, 16, 20 UTC); inputs cut at the close",
    "sources": {
        "rr25_30d": {"source": "research_tools/options_30d (registered 30-day maturity pilot, eligible-90d bracket)",
                     "max_age_s": 1800, "needs": "two captures 3h50m-4h10m apart, both eligible"},
        "basis_bp": {"source": "Binance perp 1m close vs Binance spot 1m close at the same minute", "max_age_s": 120},
        "outcome": {"source": "Binance perp 1m close at decision + 24h (the bar closing at that instant)"},
    },
    "alignment": "rr25 captures at or before the decision; basis from the minute ending at the decision; no input "
                 "observed after the decision; a missing or stale input is an abstention, never filled",
    "abstentions": ["rr25 capture missing, ineligible or older than 30 min", "no capture pair 3h50m-4h10m apart",
                    "perp or spot minute missing at the decision", "|basis| < 0.5 bp (sign undefined)"],
    "transform": "x = d_rr25 * sign(basis); z = (x - mean_train) / sd_train with mean and sd from the TRAINING window "
                 "only; z clipped to [-4, 4]",
    "horizon_h": 24,
    "position": "w = clip(z / 2, -1, 1) of equity in the perp, held 24h, one decision per 24h per block (non-"
                "overlapping evaluation: decisions at 00:00 UTC only)",
    "costs": "6 bp per unit turnover (taker fee plus half-spread, the package's PS1 ordinary scenario); stressed: 12 bp",
    "benchmark": "drift-only (w = +mean training return sign) and zero exposure; primary contrast: net return minus "
                 "zero-exposure, per decision",
    "splits": "train = first 8 weeks of eligible decisions after registration; test = later decisions; weekly blocks; "
              "no decision used in training is ever tested",
    "evaluation": "block bootstrap (weekly blocks, 2000 resamples, fixed seed) 90% interval of the mean net return per "
                  "decision; slope of y on z with the same blocks",
    "looks": "scheduled at 12, 24 and 52 test weeks; at each look only the registered primary is read",
    "multiplicity": "joins the market-study family (proposal docs/proposals/2026-11-11-market-study-multiplicity.md): "
                    "family of 5, Bonferroni alpha 0.10/5 per primary across the three looks (alpha spent 0.02/0.03/0.05 "
                    "of the 0.10/5 budget)",
    "promotion": "supported only if the 90% block interval of the net primary excludes 0 at a scheduled look, both cost "
                 "scenarios are above 0, and >= 100 independent (24h, non-overlapping) test decisions are scored",
    "retirement": "retired at the 52-week look if not supported, or at any look where the stressed-cost interval lies "
                  "wholly below 0; never re-thresholded",
}


def spec_sha256() -> str:
    return hashlib.sha256(json.dumps(SPEC, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def feature(decision_ms: int, rr_now: dict | None, rr_prior: dict | None, perp: dict | None, spot: dict | None) -> dict:
    """One decision's raw feature or its abstention. rr_* = {observed_ms, value (vol points), eligible};
    perp / spot = {close_ms, close}. Returns {state: ok | abstain, reasons, x, d_rr25, basis_bp}."""
    why = []
    lim = SPEC["sources"]["rr25_30d"]["max_age_s"] * 1000
    for name, r in (("rr25 now", rr_now), ("rr25 prior", rr_prior)):
        if not r or not r.get("eligible") or not isinstance(r.get("value"), (int, float)) or not math.isfinite(r["value"]):
            why.append(f"{name} missing or ineligible")
        elif r["observed_ms"] > decision_ms:
            why.append(f"{name} observed after the decision")
    if not why:
        if decision_ms - rr_now["observed_ms"] > lim:
            why.append("rr25 now older than 30 min")
        gap = rr_now["observed_ms"] - rr_prior["observed_ms"]
        if not (230 * 60_000 <= gap <= 250 * 60_000):
            why.append("no capture pair 3h50m-4h10m apart")
    if not perp or not spot or perp.get("close_ms") != decision_ms or spot.get("close_ms") != decision_ms:
        why.append("perp or spot minute missing at the decision")
    if why:
        return {"state": "abstain", "reasons": why, "x": None}
    basis = 1e4 * (perp["close"] / spot["close"] - 1)
    if abs(basis) < 0.5:
        return {"state": "abstain", "reasons": ["|basis| < 0.5 bp (sign undefined)"], "x": None, "basis_bp": basis}
    d = rr_now["value"] - rr_prior["value"]
    return {"state": "ok", "reasons": [], "d_rr25": d, "basis_bp": round(basis, 3), "x": d * (1 if basis > 0 else -1)}


def fit_transform(train_x: list) -> dict:
    """Training-only standardization parameters. Needs >= 30 values."""
    xs = [x for x in train_x if x is not None]
    if len(xs) < 30:
        raise ValueError(f"{len(xs)} training values; 30 required")
    return {"mean": statistics.mean(xs), "sd": statistics.stdev(xs), "n": len(xs)}


def apply_transform(x: float, t: dict) -> float:
    return max(-4.0, min(4.0, (x - t["mean"]) / t["sd"])) if t["sd"] > 0 else 0.0


def net_return(z: float, y: float, prev_w: float = 0.0, cost_bp: float = 6.0) -> tuple:
    w = max(-1.0, min(1.0, z / 2))
    return w * y - abs(w - prev_w) * cost_bp / 1e4, w


def evaluate(test: list, transform: dict, seed: int = 7, resamples: int = 2000) -> dict:
    """test: [{decision_ms, x, y}] non-overlapping decisions. Weekly block bootstrap of the mean net return minus the
    zero-exposure benchmark (which nets 0). Returns the point, the 90% interval, n and the number of blocks."""
    rows = sorted((r for r in test if r.get("x") is not None and r.get("y") is not None), key=lambda r: r["decision_ms"])
    nets, prev = [], 0.0
    for r in rows:
        n_, prev = net_return(apply_transform(r["x"], transform), r["y"], prev)
        nets.append((r["decision_ms"] // (7 * 86_400_000), n_))
    blocks = {}
    for b, v in nets:
        blocks.setdefault(b, []).append(v)
    keys = sorted(blocks)
    if len(keys) < 2:
        return {"n": len(nets), "blocks": len(keys), "point": None, "ci90": None, "state": "too few blocks"}
    rng = random.Random(seed)
    means = []
    for _ in range(resamples):
        pick = [v for k in (rng.choice(keys) for _ in keys) for v in blocks[k]]
        means.append(statistics.mean(pick))
    means.sort()
    return {"n": len(nets), "blocks": len(keys), "point": statistics.mean(v for _, v in nets),
            "ci90": (means[int(0.05 * resamples)], means[int(0.95 * resamples) - 1]), "state": "evaluated"}
