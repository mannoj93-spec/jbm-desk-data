# Paper sizing experiment PS1

Generated 2026-11-29T08:29:30.968Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-11-29T08:29:24.013Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: paused** · lifecycle paused (by job) · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1722 physical; 1722 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 57.35 days; 345 scheduled decisions; coverage 83.2%; execution delay after the 4H close: median 21.8 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 286 closed intervals over 1376.1 h; extended intervals 16.

Outcomes: executed 287; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 287

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 286 | 1376 | -10.95% | -73.8% | 14.2% | -5.20 | 0.33 | 2.6 | 42.58 / 42.58 | -13.01% | -1.73% | -0.92% |
| ordinary | VOL | 286 | 1376 | -12.11% | -82.2% | 15.4% | -5.35 | 0.38 | 6.7 | 110.14 / 110.14 | -14.01% | -2.00% | -1.01% |
| ordinary | B2 | 286 | 1376 | -14.36% | -98.7% | 15.1% | -6.52 | 0.48 | 100.9 | 1690.85 / 1690.85 | -16.76% | -2.24% | -1.10% |
| stressed | FIXED | 286 | 1376 | -10.98% | -74.1% | 14.2% | -5.22 | 0.33 | 2.6 | 77.42 / 77.42 | -13.02% | -1.73% | -0.92% |
| stressed | VOL | 286 | 1376 | -12.20% | -82.8% | 15.4% | -5.39 | 0.38 | 6.7 | 200.14 / 200.14 | -14.06% | -2.00% | -1.01% |
| stressed | B2 | 286 | 1376 | -15.55% | -107.6% | 15.1% | -7.10 | 0.48 | 101.0 | 3019.25 / 3019.25 | -17.75% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 286 | 6 | -1.164 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -16.49% | -0.00009 | -0.072 | -0.00014 |
| stressed | 286 | 6 | -1.715 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -24.79% | -0.00014 | -0.108 | -0.00018 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-11-29T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 57.4 days, 6 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
