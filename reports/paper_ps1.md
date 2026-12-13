# Paper sizing experiment PS1

Generated 2026-12-13T08:56:35.859Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-13T08:25:49.523Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2220 physical; 2220 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 71.37 days; 429 scheduled decisions; coverage 86.2%; execution delay after the 4H close: median 23.7 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 369 closed intervals over 1712.1 h; extended intervals 17.

Outcomes: executed 370; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 370

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 369 | 1712 | -16.19% | -90.4% | 19.5% | -4.62 | 0.33 | 2.4 | 47.66 / 47.66 | -20.31% | -2.23% | -1.29% |
| ordinary | VOL | 369 | 1712 | -16.48% | -92.1% | 16.6% | -5.54 | 0.34 | 6.6 | 132.13 / 132.13 | -18.75% | -2.08% | -1.13% |
| ordinary | B2 | 369 | 1712 | -16.33% | -91.2% | 15.6% | -5.84 | 0.43 | 89.9 | 1824.29 / 1824.29 | -20.07% | -2.24% | -1.10% |
| stressed | FIXED | 369 | 1712 | -16.23% | -90.6% | 19.5% | -4.63 | 0.33 | 2.4 | 86.66 / 86.66 | -20.32% | -2.23% | -1.29% |
| stressed | VOL | 369 | 1712 | -16.57% | -92.7% | 16.6% | -5.57 | 0.34 | 6.6 | 240.08 / 240.08 | -18.80% | -2.08% | -1.13% |
| stressed | B2 | 369 | 1712 | -17.60% | -99.0% | 15.6% | -6.34 | 0.43 | 90.1 | 3258.19 / 3258.19 | -21.14% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 369 | 8 | -0.302 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | 0.92% | 0.00000 | 0.004 | -0.00000 |
| stressed | 369 | 8 | -0.768 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -6.31% | -0.00003 | -0.025 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-13T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 71.4 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
