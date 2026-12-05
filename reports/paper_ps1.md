# Paper sizing experiment PS1

Generated 2026-12-05T16:27:22.844Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-05T16:27:14.627Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1950 physical; 1950 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 63.69 days; 383 scheduled decisions; coverage 84.9%; execution delay after the 4H close: median 22.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 324 closed intervals over 1528.1 h; extended intervals 16.

Outcomes: executed 325; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 325

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 324 | 1528 | -19.63% | -125.3% | 19.2% | -6.54 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 324 | 1528 | -17.92% | -113.2% | 17.4% | -6.50 | 0.37 | 6.8 | 122.18 / 122.18 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 324 | 1528 | -18.58% | -117.8% | 16.1% | -7.33 | 0.46 | 96.2 | 1766.37 / 1766.37 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 324 | 1528 | -19.67% | -125.6% | 19.2% | -6.55 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 324 | 1528 | -18.01% | -113.8% | 17.4% | -6.53 | 0.37 | 6.8 | 222.01 / 222.01 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 324 | 1528 | -19.77% | -126.3% | 16.1% | -7.86 | 0.46 | 96.3 | 3154.60 / 3154.60 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 324 | 7 | -0.830 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -4.64% | -0.00003 | -0.018 | 0.00004 |
| stressed | 324 | 7 | -1.324 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.47% | -0.00007 | -0.048 | -0.00000 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-05T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 63.7 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
