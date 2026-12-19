# Paper sizing experiment PS1

Generated 2026-12-19T00:26:47.236Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-19T00:26:39.981Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2418 physical; 2418 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 77.02 days; 463 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 402 closed intervals over 1848.1 h; extended intervals 18.

Outcomes: executed 403; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 403

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 402 | 1848 | -17.70% | -92.3% | 19.7% | -4.68 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.25% |
| ordinary | VOL | 402 | 1848 | -17.42% | -90.7% | 16.5% | -5.49 | 0.33 | 6.4 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 402 | 1848 | -17.57% | -91.6% | 15.4% | -5.93 | 0.41 | 85.6 | 1870.45 / 1883.46 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 402 | 1848 | -17.73% | -92.5% | 19.7% | -4.69 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.25% |
| stressed | VOL | 402 | 1848 | -17.52% | -91.3% | 16.5% | -5.52 | 0.33 | 6.4 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 402 | 1848 | -18.84% | -99.0% | 15.4% | -6.41 | 0.41 | 85.9 | 3330.69 / 3353.98 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 402 | 9 | -0.447 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.85% | -0.00000 | -0.003 | 0.00000 |
| stressed | 402 | 9 | -0.893 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.68% | -0.00004 | -0.031 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-19T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 77.0 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
