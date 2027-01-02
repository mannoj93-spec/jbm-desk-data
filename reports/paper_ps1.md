# Paper sizing experiment PS1

Generated 2027-01-02T05:31:48.387Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2027-01-02T04:32:56.322Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2880 physical; 2880 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 91.23 days; 548 scheduled decisions; coverage 87.6%; execution delay after the 4H close: median 25.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 479 closed intervals over 2188.2 h; extended intervals 26.

Outcomes: executed 480; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 480

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 479 | 2188 | -16.93% | -74.3% | 19.6% | -3.78 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 479 | 2188 | -16.96% | -74.4% | 16.4% | -4.54 | 0.32 | 5.7 | 141.99 / 141.99 | -19.41% | -2.08% | -1.07% |
| ordinary | B2 | 479 | 2188 | -17.26% | -75.9% | 15.5% | -4.89 | 0.39 | 79.6 | 2024.56 / 2024.56 | -20.07% | -2.24% | -1.05% |
| stressed | FIXED | 479 | 2188 | -16.97% | -74.4% | 19.6% | -3.79 | 0.32 | 1.9 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 479 | 2188 | -17.06% | -74.9% | 16.4% | -4.57 | 0.32 | 5.7 | 257.99 / 257.99 | -19.47% | -2.08% | -1.07% |
| stressed | B2 | 479 | 2188 | -18.67% | -82.7% | 15.5% | -5.33 | 0.39 | 79.8 | 3606.34 / 3606.34 | -21.14% | -2.25% | -1.05% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 479 | 11 | -0.342 | [-1.484, 0.544] | -1.47% | -0.00001 | -0.006 | -0.00001 |
| stressed | 479 | 11 | -0.755 | [-1.950, 0.198] | -7.83% | -0.00004 | -0.034 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2027-01-02T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 91.2 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
