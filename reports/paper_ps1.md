# Paper sizing experiment PS1

Generated 2026-12-24T16:08:38.362Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-24T12:30:38.422Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2592 physical; 2592 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 82.67 days; 497 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.8 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 431 closed intervals over 1980.2 h; extended intervals 22.

Outcomes: executed 432; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 51

Execution states: completed 432

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 431 | 1980 | -16.24% | -78.4% | 19.6% | -4.01 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 431 | 1980 | -16.36% | -79.0% | 16.3% | -4.86 | 0.33 | 6.0 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 431 | 1980 | -16.37% | -79.1% | 15.3% | -5.17 | 0.40 | 83.7 | 1943.38 / 1943.38 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 431 | 1980 | -16.27% | -78.6% | 19.6% | -4.02 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 431 | 1980 | -16.46% | -79.6% | 16.3% | -4.89 | 0.33 | 6.0 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 431 | 1980 | -17.72% | -86.3% | 15.3% | -5.64 | 0.40 | 83.9 | 3461.20 / 3461.20 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 431 | 10 | -0.312 | [-1.657, 0.548] | -0.02% | -0.00000 | -0.000 | -0.00000 |
| stressed | 431 | 10 | -0.753 | [-2.143, 0.182] | -6.71% | -0.00004 | -0.028 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-24T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 82.7 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
