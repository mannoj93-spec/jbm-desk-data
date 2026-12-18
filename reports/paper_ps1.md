# Paper sizing experiment PS1

Generated 2026-12-18T16:27:08.130Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-18T16:27:02.868Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2406 physical; 2406 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 76.69 days; 461 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 400 closed intervals over 1840.1 h; extended intervals 18.

Outcomes: executed 401; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 401

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 400 | 1840 | -17.83% | -93.5% | 19.8% | -4.72 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.25% |
| ordinary | VOL | 400 | 1840 | -17.51% | -91.6% | 16.6% | -5.53 | 0.33 | 6.4 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 400 | 1840 | -17.64% | -92.4% | 15.5% | -5.97 | 0.41 | 86.0 | 1870.45 / 1870.45 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 400 | 1840 | -17.86% | -93.7% | 19.8% | -4.73 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.25% |
| stressed | VOL | 400 | 1840 | -17.61% | -92.2% | 16.6% | -5.56 | 0.33 | 6.5 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 400 | 1840 | -18.91% | -99.8% | 15.5% | -6.45 | 0.41 | 86.2 | 3330.69 / 3330.69 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 400 | 9 | -0.442 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.73% | -0.00000 | -0.003 | 0.00001 |
| stressed | 400 | 9 | -0.889 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.59% | -0.00004 | -0.031 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-18T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 76.7 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
