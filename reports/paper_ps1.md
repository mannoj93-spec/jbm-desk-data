# Paper sizing experiment PS1

Generated 2026-12-31T07:38:26.961Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-31T04:33:16.831Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2808 physical; 2808 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 89.32 days; 536 scheduled decisions; coverage 87.3%; execution delay after the 4H close: median 25.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 467 closed intervals over 2140.2 h; extended intervals 26.

Outcomes: executed 468; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 468

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 467 | 2140 | -14.64% | -64.8% | 19.5% | -3.32 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 467 | 2140 | -14.92% | -66.1% | 16.2% | -4.08 | 0.32 | 5.8 | 141.99 / 141.99 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 467 | 2140 | -15.25% | -67.7% | 15.3% | -4.42 | 0.39 | 80.3 | 2002.83 / 2002.83 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 467 | 2140 | -14.67% | -65.0% | 19.5% | -3.33 | 0.32 | 1.9 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 467 | 2140 | -15.03% | -66.7% | 16.2% | -4.11 | 0.32 | 5.8 | 257.99 / 257.99 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 467 | 2140 | -16.67% | -74.6% | 15.3% | -4.87 | 0.39 | 80.6 | 3567.50 / 3567.50 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 467 | 11 | -0.340 | [-1.542, 0.575] | -1.56% | -0.00001 | -0.007 | -0.00002 |
| stressed | 467 | 11 | -0.762 | [-2.010, 0.215] | -7.96% | -0.00004 | -0.034 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-31T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 89.3 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
