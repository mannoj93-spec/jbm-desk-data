# Paper sizing experiment PS1

Generated 2026-12-29T00:34:44.072Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-29T00:34:34.879Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2736 physical; 2736 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 87.02 days; 523 scheduled decisions; coverage 87.2%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 455 closed intervals over 2088.2 h; extended intervals 25.

Outcomes: executed 456; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 456

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 455 | 2088 | -15.85% | -72.4% | 19.3% | -3.74 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 455 | 2088 | -16.08% | -73.5% | 16.0% | -4.58 | 0.32 | 5.7 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 455 | 2088 | -16.18% | -74.0% | 15.2% | -4.89 | 0.39 | 81.7 | 1990.76 / 1990.76 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 455 | 2088 | -15.88% | -72.5% | 19.3% | -3.75 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 455 | 2088 | -16.18% | -74.0% | 16.1% | -4.61 | 0.32 | 5.8 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 455 | 2088 | -17.58% | -81.1% | 15.2% | -5.35 | 0.39 | 81.9 | 3545.93 / 3545.93 | -21.14% | -2.25% | -1.03% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 455 | 10 | -0.303 | [-1.552, 0.570] | -0.51% | -0.00000 | -0.002 | -0.00001 |
| stressed | 455 | 10 | -0.738 | [-2.034, 0.214] | -7.05% | -0.00004 | -0.030 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-29T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 87.0 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
