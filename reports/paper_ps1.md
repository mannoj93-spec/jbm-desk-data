# Paper sizing experiment PS1

Generated 2026-12-03T08:27:40.035Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-03T08:27:33.074Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1866 physical; 1866 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 61.35 days; 369 scheduled decisions; coverage 84.3%; execution delay after the 4H close: median 22.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 310 closed intervals over 1472.1 h; extended intervals 16.

Outcomes: executed 311; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 311

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 310 | 1472 | -12.20% | -77.4% | 14.8% | -5.23 | 0.33 | 2.4 | 42.58 / 42.58 | -13.01% | -1.73% | -0.97% |
| ordinary | VOL | 310 | 1472 | -13.29% | -84.9% | 15.6% | -5.46 | 0.37 | 6.6 | 115.15 / 115.15 | -14.10% | -2.00% | -1.04% |
| ordinary | B2 | 310 | 1472 | -15.58% | -100.8% | 15.5% | -6.51 | 0.47 | 98.0 | 1743.70 / 1755.63 | -17.06% | -2.24% | -1.13% |
| stressed | FIXED | 310 | 1472 | -12.23% | -77.7% | 14.8% | -5.25 | 0.33 | 2.4 | 77.42 / 77.42 | -13.02% | -1.73% | -0.97% |
| stressed | VOL | 310 | 1472 | -13.38% | -85.5% | 15.6% | -5.49 | 0.37 | 6.6 | 209.24 / 209.24 | -14.15% | -2.00% | -1.04% |
| stressed | B2 | 310 | 1472 | -16.80% | -109.4% | 15.5% | -7.07 | 0.47 | 98.2 | 3113.99 / 3135.35 | -18.16% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 310 | 7 | -1.051 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.92% | -0.00009 | -0.071 | -0.00013 |
| stressed | 310 | 7 | -1.575 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.95% | -0.00013 | -0.107 | -0.00017 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-03T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 61.4 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
