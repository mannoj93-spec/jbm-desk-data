# Paper sizing experiment PS1

Generated 2026-12-26T04:33:06.508Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-26T04:32:55.955Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2640 physical; 2640 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 84.19 days; 506 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 439 closed intervals over 2020.2 h; extended intervals 24.

Outcomes: executed 440; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 440

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 439 | 2020 | -15.89% | -75.0% | 19.5% | -3.84 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 439 | 2020 | -16.11% | -76.2% | 16.2% | -4.69 | 0.32 | 5.9 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 439 | 2020 | -16.24% | -76.8% | 15.3% | -5.03 | 0.40 | 82.8 | 1958.58 / 1958.58 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 439 | 2020 | -15.92% | -75.2% | 19.5% | -3.85 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 439 | 2020 | -16.21% | -76.7% | 16.2% | -4.72 | 0.32 | 5.9 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 439 | 2020 | -17.61% | -84.0% | 15.3% | -5.50 | 0.40 | 83.0 | 3488.40 / 3488.40 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 439 | 10 | -0.342 | [-1.599, 0.564] | -0.66% | -0.00000 | -0.003 | -0.00001 |
| stressed | 439 | 10 | -0.780 | [-2.089, 0.210] | -7.28% | -0.00004 | -0.031 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-26T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 84.2 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
