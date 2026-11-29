# Paper sizing experiment PS1

Generated 2026-11-29T22:57:02.927Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-11-29T20:28:17.454Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: paused** · lifecycle paused (by job) · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1740 physical; 1740 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 57.96 days; 348 scheduled decisions; coverage 83.3%; execution delay after the 4H close: median 21.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 289 closed intervals over 1388.1 h; extended intervals 16.

Outcomes: executed 290; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 290

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 289 | 1388 | -10.24% | -68.2% | 14.2% | -4.79 | 0.33 | 2.5 | 42.58 / 42.58 | -13.01% | -1.73% | -0.92% |
| ordinary | VOL | 289 | 1388 | -11.58% | -77.7% | 15.3% | -5.06 | 0.38 | 6.6 | 110.14 / 110.14 | -14.01% | -2.00% | -1.01% |
| ordinary | B2 | 289 | 1388 | -13.66% | -92.7% | 15.2% | -6.10 | 0.48 | 100.8 | 1702.76 / 1702.76 | -16.76% | -2.24% | -1.10% |
| stressed | FIXED | 289 | 1388 | -10.28% | -68.4% | 14.2% | -4.81 | 0.33 | 2.6 | 77.42 / 77.42 | -13.02% | -1.73% | -0.92% |
| stressed | VOL | 289 | 1388 | -11.66% | -78.3% | 15.3% | -5.10 | 0.38 | 6.7 | 200.14 / 200.14 | -14.06% | -2.00% | -1.01% |
| stressed | B2 | 289 | 1388 | -14.87% | -101.6% | 15.2% | -6.69 | 0.48 | 101.0 | 3040.59 / 3040.59 | -17.75% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 289 | 6 | -1.041 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -14.99% | -0.00008 | -0.066 | -0.00013 |
| stressed | 289 | 6 | -1.591 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -23.30% | -0.00013 | -0.102 | -0.00018 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-11-29T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 58.0 days, 6 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
