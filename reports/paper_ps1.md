# Paper sizing experiment PS1

Generated 2026-11-30T06:55:19.909Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-11-30T04:29:48.652Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: paused** · lifecycle paused (by job) · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1752 physical; 1752 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 58.29 days; 350 scheduled decisions; coverage 83.4%; execution delay after the 4H close: median 21.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 291 closed intervals over 1396.2 h; extended intervals 16.

Outcomes: executed 292; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 292

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 291 | 1396 | -10.29% | -68.1% | 14.2% | -4.80 | 0.33 | 2.5 | 42.58 / 42.58 | -13.01% | -1.73% | -0.92% |
| ordinary | VOL | 291 | 1396 | -11.61% | -77.5% | 15.3% | -5.06 | 0.38 | 6.6 | 110.14 / 110.14 | -14.01% | -2.00% | -1.01% |
| ordinary | B2 | 291 | 1396 | -13.73% | -92.7% | 15.1% | -6.12 | 0.48 | 100.9 | 1713.02 / 1713.02 | -16.76% | -2.24% | -1.10% |
| stressed | FIXED | 291 | 1396 | -10.32% | -68.3% | 14.2% | -4.82 | 0.33 | 2.5 | 77.42 / 77.42 | -13.02% | -1.73% | -0.92% |
| stressed | VOL | 291 | 1396 | -11.70% | -78.0% | 15.3% | -5.10 | 0.38 | 6.6 | 200.14 / 200.14 | -14.06% | -2.00% | -1.01% |
| stressed | B2 | 291 | 1396 | -14.95% | -101.6% | 15.1% | -6.71 | 0.48 | 101.1 | 3058.99 / 3058.99 | -17.75% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 291 | 6 | -1.060 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -15.24% | -0.00008 | -0.067 | -0.00013 |
| stressed | 291 | 6 | -1.613 | unavailable: 6 complete block(s) of 42 intervals; PS1 needs 10 | -23.55% | -0.00013 | -0.103 | -0.00018 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-11-30T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 58.3 days, 6 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
