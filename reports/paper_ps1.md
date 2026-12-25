# Paper sizing experiment PS1

Generated 2026-12-25T16:05:20.931Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-25T12:30:52.742Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2622 physical; 2622 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 83.67 days; 503 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 436 closed intervals over 2004.2 h; extended intervals 23.

Outcomes: executed 437; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 437

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 436 | 2004 | -15.11% | -71.6% | 19.5% | -3.67 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 436 | 2004 | -15.55% | -73.9% | 16.2% | -4.55 | 0.32 | 6.0 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 436 | 2004 | -15.72% | -74.8% | 15.2% | -4.90 | 0.40 | 83.0 | 1948.77 / 1948.77 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 436 | 2004 | -15.15% | -71.8% | 19.5% | -3.68 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 436 | 2004 | -15.65% | -74.4% | 16.2% | -4.58 | 0.32 | 6.0 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 436 | 2004 | -17.09% | -81.9% | 15.3% | -5.37 | 0.40 | 83.2 | 3470.84 / 3470.84 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 436 | 10 | -0.353 | [-1.654, 0.554] | -0.88% | -0.00000 | -0.004 | -0.00002 |
| stressed | 436 | 10 | -0.791 | [-2.125, 0.194] | -7.51% | -0.00004 | -0.032 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-25T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 83.7 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
