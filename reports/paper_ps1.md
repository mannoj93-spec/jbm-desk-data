# Paper sizing experiment PS1

Generated 2026-11-30T16:28:38.513Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-11-30T16:28:31.056Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1770 physical; 1770 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 58.69 days; 353 scheduled decisions; coverage 83.6%; execution delay after the 4H close: median 22.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 294 closed intervals over 1408.1 h; extended intervals 16.

Outcomes: executed 295; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 295

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 294 | 1408 | -10.90% | -71.8% | 14.2% | -5.07 | 0.33 | 2.5 | 42.58 / 42.58 | -13.01% | -1.73% | -0.92% |
| ordinary | VOL | 294 | 1408 | -12.08% | -80.1% | 15.2% | -5.25 | 0.38 | 6.6 | 110.14 / 110.14 | -14.01% | -2.00% | -1.01% |
| ordinary | B2 | 294 | 1408 | -14.18% | -95.2% | 15.1% | -6.31 | 0.48 | 100.5 | 1717.99 / 1717.99 | -16.76% | -2.24% | -1.10% |
| stressed | FIXED | 294 | 1408 | -10.93% | -72.0% | 14.2% | -5.09 | 0.33 | 2.5 | 77.42 / 77.42 | -13.02% | -1.73% | -0.92% |
| stressed | VOL | 294 | 1408 | -12.16% | -80.7% | 15.2% | -5.29 | 0.38 | 6.6 | 200.14 / 200.14 | -14.06% | -2.00% | -1.01% |
| stressed | B2 | 294 | 1408 | -15.40% | -104.0% | 15.1% | -6.90 | 0.48 | 100.6 | 3067.90 / 3067.90 | -17.75% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 294 | 7 | -1.056 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.08% | -0.00008 | -0.066 | -0.00013 |
| stressed | 294 | 7 | -1.609 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.35% | -0.00013 | -0.102 | -0.00017 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-11-30T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 58.7 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
