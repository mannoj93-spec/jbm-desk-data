# Paper sizing experiment PS1

Generated 2026-12-30T00:33:32.207Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-30T00:33:25.305Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2772 physical; 2772 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 88.02 days; 529 scheduled decisions; coverage 87.3%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 461 closed intervals over 2112.2 h; extended intervals 25.

Outcomes: executed 462; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 462

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 461 | 2112 | -16.39% | -74.2% | 19.2% | -3.86 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 461 | 2112 | -16.47% | -74.7% | 16.0% | -4.68 | 0.32 | 5.7 | 137.09 / 141.99 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 461 | 2112 | -16.65% | -75.5% | 15.1% | -5.01 | 0.39 | 81.0 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 461 | 2112 | -16.43% | -74.4% | 19.2% | -3.87 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 461 | 2112 | -16.57% | -75.2% | 16.0% | -4.71 | 0.32 | 5.7 | 249.10 / 257.99 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 461 | 2112 | -18.04% | -82.5% | 15.1% | -5.47 | 0.39 | 81.2 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 461 | 10 | -0.332 | [-1.552, 0.570] | -0.89% | -0.00000 | -0.004 | -0.00001 |
| stressed | 461 | 10 | -0.765 | [-2.014, 0.228] | -7.38% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-30T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 88.0 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
