# Paper sizing experiment PS1

Generated 2026-12-04T04:28:17.718Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-04T04:28:10.307Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1896 physical; 1896 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 62.19 days; 374 scheduled decisions; coverage 84.5%; execution delay after the 4H close: median 22.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 315 closed intervals over 1492.1 h; extended intervals 16.

Outcomes: executed 316; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 316

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 315 | 1492 | -14.10% | -89.2% | 16.6% | -5.36 | 0.33 | 2.7 | 47.66 / 47.66 | -14.75% | -2.23% | -1.11% |
| ordinary | VOL | 315 | 1492 | -14.79% | -94.0% | 16.8% | -5.61 | 0.37 | 6.9 | 122.18 / 122.18 | -15.87% | -2.08% | -1.13% |
| ordinary | B2 | 315 | 1492 | -16.55% | -106.2% | 15.9% | -6.69 | 0.47 | 97.8 | 1760.34 / 1760.34 | -18.10% | -2.24% | -1.17% |
| stressed | FIXED | 315 | 1492 | -14.13% | -89.5% | 16.6% | -5.37 | 0.33 | 2.7 | 86.66 / 86.66 | -14.76% | -2.23% | -1.11% |
| stressed | VOL | 315 | 1492 | -14.88% | -94.6% | 16.8% | -5.64 | 0.37 | 6.9 | 222.01 / 222.01 | -15.92% | -2.08% | -1.13% |
| stressed | B2 | 315 | 1492 | -17.77% | -114.8% | 15.9% | -7.23 | 0.47 | 98.0 | 3143.80 / 3143.80 | -19.20% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 315 | 7 | -1.079 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.25% | -0.00007 | -0.050 | -0.00009 |
| stressed | 315 | 7 | -1.587 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -20.23% | -0.00011 | -0.083 | -0.00014 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-04T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 62.2 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
