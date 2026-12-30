# Paper sizing experiment PS1

Generated 2026-12-30T22:48:36.281Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-30T20:32:07.706Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2796 physical; 2796 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 88.95 days; 534 scheduled decisions; coverage 87.3%; execution delay after the 4H close: median 25.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 465 closed intervals over 2132.2 h; extended intervals 26.

Outcomes: executed 466; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 466

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 465 | 2132 | -16.22% | -72.7% | 19.2% | -3.79 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 465 | 2132 | -16.33% | -73.2% | 15.9% | -4.60 | 0.32 | 5.8 | 141.99 / 141.99 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 465 | 2132 | -16.51% | -74.2% | 15.0% | -4.93 | 0.39 | 80.3 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 465 | 2132 | -16.26% | -72.9% | 19.2% | -3.80 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 465 | 2132 | -16.43% | -73.8% | 15.9% | -4.63 | 0.32 | 5.8 | 257.99 / 257.99 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 465 | 2132 | -17.91% | -81.1% | 15.0% | -5.39 | 0.39 | 80.5 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 465 | 11 | -0.328 | [-1.559, 0.569] | -0.91% | -0.00000 | -0.004 | -0.00001 |
| stressed | 465 | 11 | -0.757 | [-2.035, 0.233] | -7.31% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-30T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 89.0 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
