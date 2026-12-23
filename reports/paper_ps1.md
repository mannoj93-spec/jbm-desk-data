# Paper sizing experiment PS1

Generated 2026-12-23T00:33:46.377Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-23T00:33:38.773Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2544 physical; 2544 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 81.02 days; 487 scheduled decisions; coverage 87.1%; execution delay after the 4H close: median 24.7 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 423 closed intervals over 1944.2 h; extended intervals 21.

Outcomes: executed 424; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 49

Execution states: completed 424

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 423 | 1944 | -16.69% | -82.3% | 19.7% | -4.18 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 423 | 1944 | -16.69% | -82.3% | 16.4% | -5.02 | 0.33 | 6.1 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 423 | 1944 | -16.83% | -83.0% | 15.4% | -5.40 | 0.40 | 83.8 | 1914.56 / 1922.57 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 423 | 1944 | -16.73% | -82.5% | 19.7% | -4.19 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 423 | 1944 | -16.79% | -82.8% | 16.4% | -5.05 | 0.33 | 6.1 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 423 | 1944 | -18.15% | -90.3% | 15.4% | -5.87 | 0.40 | 84.0 | 3409.63 / 3423.95 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 423 | 10 | -0.378 | [-1.693, 0.569] | -0.75% | -0.00000 | -0.003 | -0.00000 |
| stressed | 423 | 10 | -0.817 | [-2.172, 0.200] | -7.44% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-23T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 81.0 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
