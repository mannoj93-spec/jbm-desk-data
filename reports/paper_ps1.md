# Paper sizing experiment PS1

Generated 2026-12-12T16:26:15.062Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-12T16:26:08.483Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2196 physical; 2196 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 70.68 days; 425 scheduled decisions; coverage 86.1%; execution delay after the 4H close: median 23.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 365 closed intervals over 1696.1 h; extended intervals 17.

Outcomes: executed 366; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 366

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 365 | 1696 | -16.34% | -92.2% | 19.6% | -4.70 | 0.33 | 2.4 | 47.66 / 47.66 | -20.31% | -2.23% | -1.29% |
| ordinary | VOL | 365 | 1696 | -16.56% | -93.5% | 16.7% | -5.60 | 0.34 | 6.4 | 127.10 / 132.13 | -18.75% | -2.08% | -1.13% |
| ordinary | B2 | 365 | 1696 | -16.36% | -92.3% | 15.7% | -5.89 | 0.43 | 90.2 | 1814.39 / 1814.39 | -20.07% | -2.24% | -1.10% |
| stressed | FIXED | 365 | 1696 | -16.38% | -92.4% | 19.6% | -4.71 | 0.33 | 2.4 | 86.66 / 86.66 | -20.32% | -2.23% | -1.29% |
| stressed | VOL | 365 | 1696 | -16.65% | -94.1% | 16.7% | -5.63 | 0.34 | 6.4 | 230.93 / 240.08 | -18.80% | -2.08% | -1.13% |
| stressed | B2 | 365 | 1696 | -17.62% | -100.1% | 15.7% | -6.39 | 0.43 | 90.4 | 3240.47 / 3240.47 | -21.14% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 365 | 8 | -0.296 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | 1.21% | 0.00001 | 0.005 | -0.00000 |
| stressed | 365 | 8 | -0.763 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -6.06% | -0.00003 | -0.024 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-12T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 70.7 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
