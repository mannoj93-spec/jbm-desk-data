# Paper sizing experiment PS1

Generated 2026-12-29T08:32:49.109Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-29T08:32:39.803Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2748 physical; 2748 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 87.36 days; 525 scheduled decisions; coverage 87.2%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 457 closed intervals over 2096.2 h; extended intervals 25.

Outcomes: executed 458; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 458

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 457 | 2096 | -16.08% | -73.3% | 19.3% | -3.79 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 457 | 2096 | -16.25% | -74.1% | 16.0% | -4.63 | 0.32 | 5.7 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 457 | 2096 | -16.39% | -74.8% | 15.1% | -4.94 | 0.39 | 81.6 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 457 | 2096 | -16.11% | -73.4% | 19.3% | -3.80 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 457 | 2096 | -16.35% | -74.6% | 16.0% | -4.65 | 0.32 | 5.7 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 457 | 2096 | -17.79% | -81.9% | 15.1% | -5.41 | 0.39 | 81.8 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.03% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 457 | 10 | -0.318 | [-1.546, 0.579] | -0.73% | -0.00000 | -0.003 | -0.00001 |
| stressed | 457 | 10 | -0.753 | [-2.030, 0.237] | -7.26% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-29T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 87.4 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
