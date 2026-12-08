# Paper sizing experiment PS1

Generated 2026-12-08T04:25:51.739Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-08T04:25:44.542Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2040 physical; 2040 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 66.18 days; 398 scheduled decisions; coverage 85.4%; execution delay after the 4H close: median 22.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 339 closed intervals over 1588.1 h; extended intervals 16.

Outcomes: executed 340; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 340

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 339 | 1588 | -16.96% | -102.5% | 19.6% | -5.24 | 0.33 | 2.5 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 339 | 1588 | -16.79% | -101.4% | 17.2% | -5.90 | 0.36 | 6.8 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 339 | 1588 | -17.20% | -104.1% | 16.0% | -6.52 | 0.44 | 93.3 | 1771.43 / 1771.43 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 339 | 1588 | -17.00% | -102.8% | 19.6% | -5.25 | 0.33 | 2.5 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 339 | 1588 | -16.88% | -102.0% | 17.2% | -5.93 | 0.36 | 6.8 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 339 | 1588 | -18.42% | -112.3% | 16.0% | -7.03 | 0.44 | 93.5 | 3163.59 / 3163.59 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 339 | 8 | -0.619 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -2.73% | -0.00001 | -0.011 | -0.00001 |
| stressed | 339 | 8 | -1.096 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -10.26% | -0.00005 | -0.040 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-08T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 66.2 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
