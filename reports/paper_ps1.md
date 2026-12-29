# Paper sizing experiment PS1

Generated 2026-12-29T13:11:45.466Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-29T12:12:46.679Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2754 physical; 2754 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 87.55 days; 526 scheduled decisions; coverage 87.3%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 458 closed intervals over 2099.9 h; extended intervals 25.

Outcomes: executed 459; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 459

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 458 | 2100 | -16.25% | -74.0% | 19.3% | -3.83 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 458 | 2100 | -16.37% | -74.6% | 16.0% | -4.66 | 0.32 | 5.7 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 458 | 2100 | -16.53% | -75.4% | 15.1% | -4.99 | 0.39 | 81.4 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 458 | 2100 | -16.28% | -74.1% | 19.3% | -3.84 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 458 | 2100 | -16.47% | -75.1% | 16.0% | -4.69 | 0.32 | 5.7 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 458 | 2100 | -17.93% | -82.4% | 15.1% | -5.45 | 0.39 | 81.7 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.03% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 458 | 10 | -0.326 | [-1.547, 0.562] | -0.82% | -0.00000 | -0.003 | -0.00001 |
| stressed | 458 | 10 | -0.761 | [-2.026, 0.212] | -7.34% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-29T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 87.5 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
