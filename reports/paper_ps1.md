# Paper sizing experiment PS1

Generated 2026-12-03T04:27:35.459Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-03T04:27:29.636Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1860 physical; 1860 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 61.19 days; 368 scheduled decisions; coverage 84.2%; execution delay after the 4H close: median 22.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 309 closed intervals over 1468.1 h; extended intervals 16.

Outcomes: executed 310; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 310

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 309 | 1468 | -10.81% | -68.3% | 14.3% | -4.79 | 0.33 | 2.4 | 42.58 / 42.58 | -13.01% | -1.73% | -0.90% |
| ordinary | VOL | 309 | 1468 | -12.01% | -76.4% | 15.1% | -5.05 | 0.38 | 6.3 | 110.14 / 115.15 | -14.01% | -2.00% | -0.98% |
| ordinary | B2 | 309 | 1468 | -14.27% | -91.9% | 15.0% | -6.13 | 0.47 | 98.3 | 1743.70 / 1743.70 | -16.76% | -2.24% | -1.07% |
| stressed | FIXED | 309 | 1468 | -10.85% | -68.5% | 14.3% | -4.81 | 0.33 | 2.4 | 77.42 / 77.42 | -13.02% | -1.73% | -0.90% |
| stressed | VOL | 309 | 1468 | -12.10% | -76.9% | 15.1% | -5.09 | 0.38 | 6.3 | 200.14 / 209.24 | -14.06% | -2.00% | -0.98% |
| stressed | B2 | 309 | 1468 | -15.50% | -100.5% | 15.0% | -6.71 | 0.47 | 98.4 | 3113.99 / 3113.99 | -17.75% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 309 | 7 | -1.073 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.50% | -0.00008 | -0.069 | -0.00013 |
| stressed | 309 | 7 | -1.616 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.58% | -0.00013 | -0.105 | -0.00017 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-03T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 61.2 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
