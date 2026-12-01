# Paper sizing experiment PS1

Generated 2026-12-01T03:20:01.766Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-01T00:26:48.192Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1782 physical; 1782 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 59.14 days; 355 scheduled decisions; coverage 83.7%; execution delay after the 4H close: median 22.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 296 closed intervals over 1416.1 h; extended intervals 16.

Outcomes: executed 297; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 297

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 296 | 1416 | -10.71% | -70.1% | 14.3% | -4.90 | 0.33 | 2.5 | 42.58 / 42.58 | -13.01% | -1.73% | -0.92% |
| ordinary | VOL | 296 | 1416 | -11.93% | -78.6% | 15.3% | -5.14 | 0.38 | 6.5 | 110.14 / 110.14 | -14.01% | -2.00% | -1.01% |
| ordinary | B2 | 296 | 1416 | -14.02% | -93.5% | 15.2% | -6.16 | 0.48 | 100.0 | 1717.99 / 1724.04 | -16.76% | -2.24% | -1.10% |
| stressed | FIXED | 296 | 1416 | -10.74% | -70.3% | 14.3% | -4.91 | 0.33 | 2.5 | 77.42 / 77.42 | -13.02% | -1.73% | -0.92% |
| stressed | VOL | 296 | 1416 | -12.02% | -79.2% | 15.3% | -5.17 | 0.38 | 6.5 | 200.14 / 200.14 | -14.06% | -2.00% | -1.01% |
| stressed | B2 | 296 | 1416 | -15.24% | -102.3% | 15.2% | -6.74 | 0.48 | 100.1 | 3067.90 / 3078.75 | -17.75% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 296 | 7 | -1.024 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -14.86% | -0.00008 | -0.066 | -0.00013 |
| stressed | 296 | 7 | -1.569 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.09% | -0.00013 | -0.101 | -0.00017 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-01T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 59.1 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
