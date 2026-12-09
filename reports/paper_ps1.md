# Paper sizing experiment PS1

Generated 2026-12-09T18:35:54.162Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-09T16:27:39.934Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2088 physical; 2088 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 67.77 days; 407 scheduled decisions; coverage 85.5%; execution delay after the 4H close: median 23.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 347 closed intervals over 1624.1 h; extended intervals 17.

Outcomes: executed 348; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 348

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 347 | 1624 | -14.92% | -87.2% | 19.7% | -4.42 | 0.33 | 2.5 | 47.66 / 47.66 | -20.31% | -2.23% | -1.33% |
| ordinary | VOL | 347 | 1624 | -16.02% | -94.1% | 17.1% | -5.51 | 0.35 | 6.7 | 127.10 / 127.10 | -18.75% | -2.08% | -1.15% |
| ordinary | B2 | 347 | 1624 | -16.22% | -95.5% | 15.9% | -5.99 | 0.44 | 91.7 | 1776.32 / 1786.19 | -20.07% | -2.24% | -1.13% |
| stressed | FIXED | 347 | 1624 | -14.96% | -87.4% | 19.7% | -4.43 | 0.33 | 2.5 | 86.66 / 86.66 | -20.32% | -2.23% | -1.33% |
| stressed | VOL | 347 | 1624 | -16.11% | -94.7% | 17.1% | -5.55 | 0.35 | 6.7 | 230.93 / 230.93 | -18.80% | -2.08% | -1.15% |
| stressed | B2 | 347 | 1624 | -17.46% | -103.5% | 15.9% | -6.49 | 0.44 | 91.9 | 3172.31 / 3189.96 | -21.14% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 347 | 8 | -0.478 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -1.35% | -0.00001 | -0.005 | -0.00004 |
| stressed | 347 | 8 | -0.945 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -8.74% | -0.00005 | -0.034 | -0.00009 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-09T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 67.8 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
