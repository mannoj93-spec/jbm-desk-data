# Paper sizing experiment PS1

Generated 2026-12-30T08:33:16.753Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-30T08:33:08.804Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2784 physical; 2784 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 88.36 days; 531 scheduled decisions; coverage 87.4%; execution delay after the 4H close: median 25.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 463 closed intervals over 2120.2 h; extended intervals 25.

Outcomes: executed 464; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 464

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 463 | 2120 | -16.08% | -72.4% | 19.2% | -3.76 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 463 | 2120 | -16.20% | -73.0% | 16.0% | -4.58 | 0.32 | 5.9 | 141.99 / 141.99 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 463 | 2120 | -16.39% | -74.0% | 15.1% | -4.91 | 0.39 | 80.7 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 463 | 2120 | -16.11% | -72.6% | 19.2% | -3.77 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 463 | 2120 | -16.30% | -73.5% | 16.0% | -4.61 | 0.32 | 5.9 | 257.99 / 257.99 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 463 | 2120 | -17.79% | -80.9% | 15.1% | -5.37 | 0.39 | 81.0 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 463 | 11 | -0.329 | [-1.542, 0.559] | -0.95% | -0.00000 | -0.004 | -0.00001 |
| stressed | 463 | 11 | -0.760 | [-2.010, 0.206] | -7.39% | -0.00004 | -0.032 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-30T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 88.4 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
