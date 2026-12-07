# Paper sizing experiment PS1

Generated 2026-12-07T00:25:02.140Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-07T00:24:57.655Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1998 physical; 1998 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 65.02 days; 391 scheduled decisions; coverage 85.2%; execution delay after the 4H close: median 22.7 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 332 closed intervals over 1560.1 h; extended intervals 16.

Outcomes: executed 333; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 333

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 332 | 1560 | -17.22% | -106.1% | 19.6% | -5.42 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 332 | 1560 | -16.89% | -103.9% | 17.3% | -5.99 | 0.36 | 6.9 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 332 | 1560 | -17.30% | -106.6% | 16.1% | -6.62 | 0.45 | 94.7 | 1771.43 / 1771.43 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 332 | 1560 | -17.26% | -106.4% | 19.6% | -5.43 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 332 | 1560 | -16.98% | -104.5% | 17.3% | -6.03 | 0.36 | 6.9 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 332 | 1560 | -18.51% | -114.9% | 16.1% | -7.13 | 0.45 | 94.9 | 3163.59 / 3163.59 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 332 | 7 | -0.626 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -2.74% | -0.00001 | -0.011 | -0.00000 |
| stressed | 332 | 7 | -1.107 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -10.40% | -0.00006 | -0.040 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-07T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 65.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
