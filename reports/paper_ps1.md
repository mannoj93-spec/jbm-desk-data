# Paper sizing experiment PS1

Generated 2026-12-22T04:29:45.474Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-22T04:29:37.592Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2520 physical; 2520 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 80.19 days; 482 scheduled decisions; coverage 87.1%; execution delay after the 4H close: median 24.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 419 closed intervals over 1924.2 h; extended intervals 20.

Outcomes: executed 420; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 48

Execution states: completed 420

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 419 | 1924 | -17.72% | -88.8% | 19.6% | -4.53 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.26% |
| ordinary | VOL | 419 | 1924 | -17.43% | -87.2% | 16.4% | -5.33 | 0.33 | 6.2 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 419 | 1924 | -17.53% | -87.7% | 15.3% | -5.72 | 0.40 | 84.6 | 1914.56 / 1914.56 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 419 | 1924 | -17.75% | -89.0% | 19.6% | -4.54 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.26% |
| stressed | VOL | 419 | 1924 | -17.53% | -87.7% | 16.4% | -5.36 | 0.33 | 6.2 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 419 | 1924 | -18.84% | -95.0% | 15.3% | -6.19 | 0.40 | 84.8 | 3409.63 / 3409.63 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 419 | 9 | -0.386 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.53% | -0.00000 | -0.002 | 0.00001 |
| stressed | 419 | 9 | -0.830 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.29% | -0.00004 | -0.030 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-22T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 80.2 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
