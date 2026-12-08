# Paper sizing experiment PS1

Generated 2026-12-08T16:27:57.395Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-08T12:24:51.106Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2052 physical; 2052 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 66.69 days; 401 scheduled decisions; coverage 85.3%; execution delay after the 4H close: median 22.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 341 closed intervals over 1596.1 h; extended intervals 16.

Outcomes: executed 342; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 342

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 341 | 1596 | -16.51% | -99.0% | 19.5% | -5.07 | 0.33 | 2.5 | 47.66 / 47.66 | -20.31% | -2.23% | -1.33% |
| ordinary | VOL | 341 | 1596 | -16.62% | -99.8% | 17.1% | -5.82 | 0.36 | 6.8 | 127.10 / 127.10 | -18.75% | -2.08% | -1.15% |
| ordinary | B2 | 341 | 1596 | -17.04% | -102.5% | 15.9% | -6.43 | 0.44 | 92.9 | 1771.43 / 1776.32 | -20.07% | -2.24% | -1.13% |
| stressed | FIXED | 341 | 1596 | -16.54% | -99.3% | 19.5% | -5.08 | 0.33 | 2.5 | 86.66 / 86.66 | -20.32% | -2.23% | -1.33% |
| stressed | VOL | 341 | 1596 | -16.71% | -100.4% | 17.2% | -5.85 | 0.36 | 6.8 | 230.93 / 230.93 | -18.80% | -2.08% | -1.15% |
| stressed | B2 | 341 | 1596 | -18.26% | -110.6% | 15.9% | -6.94 | 0.44 | 93.1 | 3163.59 / 3172.31 | -21.14% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 341 | 8 | -0.617 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -2.79% | -0.00001 | -0.011 | -0.00002 |
| stressed | 341 | 8 | -1.092 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -10.28% | -0.00005 | -0.040 | -0.00006 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-08T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 66.7 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
