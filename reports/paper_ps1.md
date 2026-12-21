# Paper sizing experiment PS1

Generated 2026-12-21T06:38:30.493Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-21T04:27:36.944Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2484 physical; 2484 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 79.28 days; 476 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.5 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 413 closed intervals over 1900.1 h; extended intervals 20.

Outcomes: executed 414; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 48

Execution states: completed 414

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 413 | 1900 | -17.83% | -90.5% | 19.7% | -4.60 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.26% |
| ordinary | VOL | 413 | 1900 | -17.51% | -88.7% | 16.4% | -5.40 | 0.33 | 6.3 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 413 | 1900 | -17.60% | -89.3% | 15.4% | -5.79 | 0.41 | 85.5 | 1914.56 / 1914.56 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 413 | 1900 | -17.86% | -90.7% | 19.7% | -4.61 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.26% |
| stressed | VOL | 413 | 1900 | -17.61% | -89.3% | 16.4% | -5.43 | 0.33 | 6.3 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 413 | 1900 | -18.91% | -96.7% | 15.4% | -6.27 | 0.41 | 85.7 | 3409.63 / 3409.63 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 413 | 9 | -0.389 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.51% | -0.00000 | -0.002 | 0.00001 |
| stressed | 413 | 9 | -0.837 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.35% | -0.00004 | -0.030 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-21T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 79.3 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
