# Paper sizing experiment PS1

Generated 2026-12-04T00:26:10.955Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-04T00:26:06.358Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1890 physical; 1890 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 62.02 days; 373 scheduled decisions; coverage 84.5%; execution delay after the 4H close: median 22.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 314 closed intervals over 1488.1 h; extended intervals 16.

Outcomes: executed 315; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 315

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 314 | 1488 | -13.63% | -86.2% | 16.6% | -5.19 | 0.33 | 2.7 | 47.66 / 47.66 | -14.75% | -2.23% | -1.11% |
| ordinary | VOL | 314 | 1488 | -14.53% | -92.4% | 16.8% | -5.51 | 0.37 | 6.9 | 122.18 / 122.18 | -15.87% | -2.08% | -1.13% |
| ordinary | B2 | 314 | 1488 | -16.40% | -105.5% | 15.9% | -6.63 | 0.47 | 97.8 | 1755.63 / 1760.34 | -18.10% | -2.24% | -1.17% |
| stressed | FIXED | 314 | 1488 | -13.66% | -86.5% | 16.6% | -5.20 | 0.33 | 2.7 | 86.66 / 86.66 | -14.76% | -2.23% | -1.11% |
| stressed | VOL | 314 | 1488 | -14.62% | -93.0% | 16.8% | -5.54 | 0.37 | 6.9 | 222.01 / 222.01 | -15.92% | -2.08% | -1.13% |
| stressed | B2 | 314 | 1488 | -17.61% | -114.1% | 15.9% | -7.17 | 0.47 | 98.0 | 3135.35 / 3143.80 | -19.20% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 314 | 7 | -1.119 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -13.06% | -0.00007 | -0.054 | -0.00010 |
| stressed | 314 | 7 | -1.626 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -21.03% | -0.00011 | -0.086 | -0.00015 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-04T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 62.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
