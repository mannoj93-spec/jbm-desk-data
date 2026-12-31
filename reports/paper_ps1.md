# Paper sizing experiment PS1

Generated 2026-12-31T16:18:40.497Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-31T16:18:32.120Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2826 physical; 2826 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 89.68 days; 539 scheduled decisions; coverage 87.4%; execution delay after the 4H close: median 25.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 470 closed intervals over 2152.0 h; extended intervals 26.

Outcomes: executed 471; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 471

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 470 | 2152 | -15.62% | -69.1% | 19.6% | -3.53 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.20% |
| ordinary | VOL | 470 | 2152 | -15.79% | -70.0% | 16.3% | -4.30 | 0.32 | 5.8 | 141.99 / 141.99 | -19.41% | -2.08% | -1.04% |
| ordinary | B2 | 470 | 2152 | -15.99% | -70.9% | 15.4% | -4.62 | 0.39 | 80.1 | 2007.95 / 2013.06 | -20.07% | -2.24% | -1.01% |
| stressed | FIXED | 470 | 2152 | -15.66% | -69.3% | 19.6% | -3.54 | 0.32 | 1.9 | 86.66 / 86.66 | -20.32% | -2.23% | -1.20% |
| stressed | VOL | 470 | 2152 | -15.90% | -70.5% | 16.3% | -4.33 | 0.32 | 5.8 | 257.99 / 257.99 | -19.47% | -2.08% | -1.04% |
| stressed | B2 | 470 | 2152 | -17.40% | -77.8% | 15.4% | -5.07 | 0.39 | 80.4 | 3576.66 / 3585.79 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 470 | 11 | -0.319 | [-1.530, 0.590] | -0.95% | -0.00000 | -0.004 | -0.00001 |
| stressed | 470 | 11 | -0.738 | [-2.010, 0.249] | -7.34% | -0.00004 | -0.032 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-31T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 89.7 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
