#!/usr/bin/env python3
"""diagnostics_nov29 - descriptive diagnostics asked for by the Nov 29 2026 review (repo 2.31.0, item E). Read-only.
DESCRIPTIVE ONLY: no figure here is a test, an edge, a forecast-accuracy claim or a sizing recommendation, and none
changes a frozen experiment. Range accuracy (B1/B2 companion), simulated sizing (PS1) and live P&L stay separate.

  companion   RC1D opportunities with no registered B1 companion, by reason (late / rc1d-unavailable), by the RC1D
              window's event regime (a scheduled release inside the window or not) and by horizon
  ps1         per arm: fills, rebalances, turnover (sum of |traded notional| / mean equity), costs versus mid and
              fees, and exposure (mean and max |BTC notional| / equity), from streams/ps1/executions.jsonl
  options     the 30-day maturity pilot and the legacy 45-day bracket side by side, each with its own filter and
              denominator (reports/market_study_health.json)

    python scripts/diagnostics_nov29.py
"""
from __future__ import annotations

import collections
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "diagnostics-nov29-1.0.0"


def rows(p):
    p = ROOT / p
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def companion():
    manifest = json.loads((ROOT / "state/forecast_manifest.json").read_text())
    regime = {}
    for fid, e in manifest.items():
        try:
            doc = json.loads((ROOT / e["frozen"]).read_text())
            regime[fid] = "release in window" if doc.get("event_regime", "").startswith("releases inside") else "no release"
        except (OSError, ValueError, KeyError):
            regime[fid] = "unknown"
    att = {}
    for r in rows("streams/rc1d-b1/attempts.jsonl"):                 # the latest attempt per companion id
        att[r.get("id")] = r
    reg = {r.get("rc1d_id") for r in rows("streams/rc1d-b1/registry.jsonl")}
    table = collections.Counter()
    for fid in manifest:
        h = fid.split("-")[2]
        if fid in reg:
            k = "registered"
        else:
            a = next((x for x in att.values() if x.get("rc1d_id") == fid), None)
            k = (a or {}).get("code", "no attempt recorded")
        table[(regime.get(fid, "unknown"), h, k)] += 1
    out = {}
    for (rg, h, k), n in sorted(table.items()):
        out.setdefault(rg, {}).setdefault(h, {})[k] = n
    return {"by_regime_and_horizon": out,
            "note": "all registered RC1D forecasts in the manifest; 'late' companions reached the job after the "
                    "window start plus the margin and were never computed (never registered)"}


def ps1():
    ex = rows("streams/ps1/executions.jsonl")
    by = collections.defaultdict(list)
    for r in ex:
        by[(r.get("scenario", "ordinary"), r.get("arm"))].append(r)
    out = {}
    for (sc, arm), rs in sorted(by.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        rs.sort(key=lambda r: r.get("fill_time_ms", 0))
        eq = [r.get("equity_post") for r in rs if isinstance(r.get("equity_post"), (int, float))]
        traded, prev = [], 0.0                                      # position change between consecutive fills
        for r in rs:
            b = r.get("btc_after") or 0.0
            traded.append(abs(b - prev) * (r.get("fill_price") or 0))
            prev = b
        expo = [abs((r.get("btc_after") or 0) * (r.get("fill_price") or 0)) / r["equity_post"] for r in rs
                if isinstance(r.get("equity_post"), (int, float)) and r["equity_post"] > 0]
        cost = sum((r.get("cost_vs_mid") or 0) for r in rs)
        fees = sum((r.get("fee") or 0) for r in rs)
        out[f"{sc} / {arm}"] = {
            "fills": len(rs), "rebalances": sum(1 for x in traded if x > 0),
            "turnover_x_mean_equity": round(sum(traded) / statistics.mean(eq), 3) if traded and eq else None,
            "cost_vs_mid_usd": round(cost, 2), "fees_usd": round(fees, 2),
            "exposure_mean": round(statistics.mean(expo), 4) if expo else None,
            "exposure_max": round(max(expo), 4) if expo else None,
            "first_fill_ms": rs[0].get("fill_time_ms") if rs else None, "last_fill_ms": rs[-1].get("fill_time_ms") if rs else None}
    rep = json.loads((ROOT / "reports/paper_ps1.json").read_text()) if (ROOT / "reports/paper_ps1.json").exists() else {}
    return {"arms": out, "report_status": rep.get("status"), "report_source_cutoff_utc": rep.get("source_cutoff_utc"),
            "note": "simulated paper fills on captured quotes; costs and turnover are descriptive and say nothing about "
                    "live execution. A less active sizing rule is a separate successor, never a change to PS1."}


def options():
    h = json.loads((ROOT / "reports/market_study_health.json").read_text())
    pilot = h.get("options_30d_pilot") or {}
    hz = (pilot.get("horizons") or {}).get("30") or {}
    return {"pilot_30d": {"filter": "eligible-90d bracket used for the 30-day maturity search (registered pilot)",
                          "closed_hours": pilot.get("closed"), "captured": pilot.get("captured"),
                          "states": hz.get("states"), "paired": hz.get("paired"),
                          "joint_value_difference": hz.get("joint_value_difference")},
            "legacy_45d": {"filter": "eligible-45d bracket (the legacy rule)", "denominator": "the same closed hours",
                           "usable": (hz.get("states") or {}).get("eligible-45d:ok")},
            "generated_ms": pilot.get("generated_ms"),
            "note": "two filters, two denominators; 'gained' hours are usable only under the 30-day search. Coverage is "
                    "not evidence about the hypothesis."}


def main():
    out = {"version": VERSION, "label": "descriptive", "companion": companion(), "ps1": ps1(), "options": options()}
    print(json.dumps(out, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
