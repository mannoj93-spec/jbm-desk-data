# Paper sizing experiment PS1

Generated 2026-12-28T12:26:48.977Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-28T12:26:38.528Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2718 physical; 2718 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 86.52 days; 520 scheduled decisions; coverage 87.1%; execution delay after the 4H close: median 25.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 452 closed intervals over 2076.1 h; extended intervals 25.

Outcomes: executed 453; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 453

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 452 | 2076 | -16.33% | -75.2% | 19.4% | -3.88 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 452 | 2076 | -16.43% | -75.7% | 16.1% | -4.71 | 0.32 | 5.8 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 452 | 2076 | -16.51% | -76.1% | 15.2% | -5.01 | 0.39 | 82.1 | 1990.76 / 1990.76 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 452 | 2076 | -16.37% | -75.4% | 19.4% | -3.89 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 452 | 2076 | -16.53% | -76.2% | 16.1% | -4.74 | 0.32 | 5.8 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 452 | 2076 | -17.90% | -83.2% | 15.2% | -5.48 | 0.39 | 82.3 | 3545.93 / 3545.93 | -21.14% | -2.25% | -1.03% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 452 | 10 | -0.304 | [-1.577, 0.557] | -0.41% | -0.00000 | -0.002 | -0.00000 |
| stressed | 452 | 10 | -0.741 | [-2.047, 0.201] | -6.98% | -0.00004 | -0.030 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-28T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 86.5 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
