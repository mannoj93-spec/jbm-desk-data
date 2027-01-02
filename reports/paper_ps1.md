# Paper sizing experiment PS1

Generated 2027-01-02T08:32:41.503Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2027-01-02T08:32:29.076Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2886 physical; 2886 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 91.36 days; 549 scheduled decisions; coverage 87.6%; execution delay after the 4H close: median 25.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 480 closed intervals over 2192.2 h; extended intervals 26.

Outcomes: executed 481; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 481

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 480 | 2192 | -17.08% | -74.8% | 19.6% | -3.81 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 480 | 2192 | -17.09% | -74.9% | 16.4% | -4.58 | 0.32 | 5.7 | 141.99 / 141.99 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 480 | 2192 | -17.41% | -76.4% | 15.5% | -4.93 | 0.39 | 79.5 | 2024.56 / 2031.44 | -20.07% | -2.24% | -1.03% |
| stressed | FIXED | 480 | 2192 | -17.12% | -75.0% | 19.6% | -3.82 | 0.32 | 1.9 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 480 | 2192 | -17.19% | -75.4% | 16.4% | -4.61 | 0.32 | 5.7 | 257.99 / 257.99 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 480 | 2192 | -18.81% | -83.3% | 15.5% | -5.37 | 0.39 | 79.7 | 3606.34 / 3618.65 | -21.14% | -2.25% | -1.03% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 480 | 11 | -0.348 | [-1.484, 0.539] | -1.53% | -0.00001 | -0.007 | -0.00001 |
| stressed | 480 | 11 | -0.760 | [-1.943, 0.182] | -7.87% | -0.00004 | -0.034 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2027-01-02T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 91.4 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
