# Paper sizing experiment PS1

Generated 2026-12-26T00:30:15.753Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-26T00:30:08.810Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2634 physical; 2634 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 84.02 days; 505 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 438 closed intervals over 2016.2 h; extended intervals 24.

Outcomes: executed 439; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 439

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 438 | 2016 | -15.42% | -72.8% | 19.5% | -3.73 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 438 | 2016 | -15.77% | -74.6% | 16.2% | -4.60 | 0.32 | 5.9 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 438 | 2016 | -15.82% | -74.8% | 15.2% | -4.91 | 0.40 | 82.9 | 1958.58 / 1958.58 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 438 | 2016 | -15.46% | -73.0% | 19.5% | -3.74 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 438 | 2016 | -15.87% | -75.1% | 16.2% | -4.63 | 0.32 | 5.9 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 438 | 2016 | -17.19% | -82.0% | 15.2% | -5.38 | 0.40 | 83.2 | 3488.40 / 3488.40 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 438 | 10 | -0.312 | [-1.658, 0.549] | -0.23% | -0.00000 | -0.001 | -0.00001 |
| stressed | 438 | 10 | -0.752 | [-2.139, 0.197] | -6.86% | -0.00004 | -0.029 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-26T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 84.0 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
