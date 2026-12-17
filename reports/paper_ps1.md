# Paper sizing experiment PS1

Generated 2026-12-17T15:28:19.693Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-17T12:25:52.539Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2364 physical; 2364 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 75.64 days; 454 scheduled decisions; coverage 86.8%; execution delay after the 4H close: median 24.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 393 closed intervals over 1812.1 h; extended intervals 18.

Outcomes: executed 394; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 394

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 393 | 1812 | -17.68% | -94.1% | 19.8% | -4.75 | 0.32 | 2.3 | 47.66 / 47.66 | -20.31% | -2.23% | -1.28% |
| ordinary | VOL | 393 | 1812 | -17.40% | -92.4% | 16.6% | -5.56 | 0.34 | 6.5 | 137.09 / 137.09 | -19.41% | -2.08% | -1.10% |
| ordinary | B2 | 393 | 1812 | -17.47% | -92.8% | 15.5% | -5.98 | 0.41 | 86.9 | 1852.38 / 1852.38 | -20.07% | -2.24% | -1.08% |
| stressed | FIXED | 393 | 1812 | -17.72% | -94.3% | 19.8% | -4.76 | 0.32 | 2.3 | 86.66 / 86.66 | -20.32% | -2.23% | -1.28% |
| stressed | VOL | 393 | 1812 | -17.50% | -93.0% | 16.6% | -5.59 | 0.34 | 6.5 | 249.10 / 249.10 | -19.47% | -2.08% | -1.10% |
| stressed | B2 | 393 | 1812 | -18.74% | -100.3% | 15.5% | -6.46 | 0.41 | 87.1 | 3308.49 / 3308.49 | -21.14% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 393 | 9 | -0.418 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.36% | -0.00000 | -0.001 | 0.00001 |
| stressed | 393 | 9 | -0.869 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.30% | -0.00004 | -0.029 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-17T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 75.6 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
