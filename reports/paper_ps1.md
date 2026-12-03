# Paper sizing experiment PS1

Generated 2026-12-03T17:59:09.056Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-03T16:26:03.345Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1878 physical; 1878 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 61.75 days; 371 scheduled decisions; coverage 84.4%; execution delay after the 4H close: median 22.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 312 closed intervals over 1480.1 h; extended intervals 16.

Outcomes: executed 313; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 313

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 312 | 1480 | -12.89% | -81.7% | 16.4% | -5.00 | 0.33 | 2.7 | 47.66 / 47.66 | -14.75% | -2.23% | -1.07% |
| ordinary | VOL | 312 | 1480 | -14.11% | -90.0% | 16.7% | -5.38 | 0.37 | 6.6 | 115.15 / 122.18 | -15.87% | -2.08% | -1.13% |
| ordinary | B2 | 312 | 1480 | -16.07% | -103.7% | 15.9% | -6.52 | 0.47 | 98.2 | 1755.63 / 1755.63 | -18.10% | -2.24% | -1.17% |
| stressed | FIXED | 312 | 1480 | -12.93% | -81.9% | 16.4% | -5.01 | 0.33 | 2.7 | 86.66 / 86.66 | -14.76% | -2.23% | -1.07% |
| stressed | VOL | 312 | 1480 | -14.19% | -90.6% | 16.7% | -5.41 | 0.37 | 6.6 | 209.24 / 222.01 | -15.92% | -2.08% | -1.13% |
| stressed | B2 | 312 | 1480 | -17.29% | -112.3% | 15.9% | -7.07 | 0.47 | 98.4 | 3135.35 / 3135.35 | -19.20% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 312 | 7 | -1.143 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -13.69% | -0.00007 | -0.056 | -0.00012 |
| stressed | 312 | 7 | -1.655 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -21.75% | -0.00012 | -0.089 | -0.00016 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-03T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 61.7 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
