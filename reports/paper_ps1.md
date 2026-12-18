# Paper sizing experiment PS1

Generated 2026-12-18T08:25:20.638Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-18T08:25:14.631Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2394 physical; 2394 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 76.35 days; 459 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 398 closed intervals over 1832.1 h; extended intervals 18.

Outcomes: executed 399; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 399

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 398 | 1832 | -18.28% | -96.5% | 19.8% | -4.88 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.28% |
| ordinary | VOL | 398 | 1832 | -17.84% | -93.9% | 16.6% | -5.67 | 0.33 | 6.5 | 137.09 / 137.09 | -19.41% | -2.08% | -1.10% |
| ordinary | B2 | 398 | 1832 | -17.89% | -94.2% | 15.5% | -6.09 | 0.41 | 86.3 | 1870.45 / 1870.45 | -20.07% | -2.24% | -1.08% |
| stressed | FIXED | 398 | 1832 | -18.31% | -96.7% | 19.8% | -4.89 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.28% |
| stressed | VOL | 398 | 1832 | -17.93% | -94.5% | 16.6% | -5.70 | 0.33 | 6.5 | 249.10 / 249.10 | -19.47% | -2.08% | -1.10% |
| stressed | B2 | 398 | 1832 | -19.16% | -101.7% | 15.5% | -6.57 | 0.41 | 86.5 | 3330.69 / 3330.69 | -21.14% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 398 | 9 | -0.418 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.29% | -0.00000 | -0.001 | 0.00001 |
| stressed | 398 | 9 | -0.867 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.18% | -0.00004 | -0.029 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-18T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 76.4 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
