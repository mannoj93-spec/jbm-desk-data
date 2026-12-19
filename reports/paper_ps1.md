# Paper sizing experiment PS1

Generated 2026-12-19T05:50:54.320Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-19T04:30:01.789Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2424 physical; 2424 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 77.24 days; 464 scheduled decisions; coverage 87.1%; execution delay after the 4H close: median 24.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 403 closed intervals over 1852.2 h; extended intervals 18.

Outcomes: executed 404; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 404

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 403 | 1852 | -17.01% | -88.2% | 19.8% | -4.45 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.25% |
| ordinary | VOL | 403 | 1852 | -16.92% | -87.7% | 16.6% | -5.29 | 0.33 | 6.4 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 403 | 1852 | -16.88% | -87.5% | 15.5% | -5.63 | 0.41 | 86.1 | 1883.46 / 1888.89 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 403 | 1852 | -17.05% | -88.4% | 19.8% | -4.46 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.25% |
| stressed | VOL | 403 | 1852 | -17.02% | -88.2% | 16.6% | -5.32 | 0.33 | 6.4 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 403 | 1852 | -18.18% | -94.9% | 15.5% | -6.10 | 0.41 | 86.3 | 3353.98 / 3363.71 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 403 | 9 | -0.339 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | 0.22% | 0.00000 | 0.001 | 0.00000 |
| stressed | 403 | 9 | -0.785 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -6.66% | -0.00003 | -0.027 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-19T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 77.2 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
