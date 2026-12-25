# Paper sizing experiment PS1

Generated 2026-12-25T20:32:19.904Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-25T20:32:09.636Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2628 physical; 2628 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 83.86 days; 504 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 437 closed intervals over 2012.2 h; extended intervals 24.

Outcomes: executed 438; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 438

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 437 | 2012 | -15.71% | -74.4% | 19.5% | -3.81 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 437 | 2012 | -15.98% | -75.8% | 16.2% | -4.67 | 0.32 | 5.9 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 437 | 2012 | -16.06% | -76.2% | 15.2% | -5.00 | 0.40 | 82.7 | 1948.77 / 1958.58 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 437 | 2012 | -15.74% | -74.6% | 19.5% | -3.82 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 437 | 2012 | -16.08% | -76.3% | 16.2% | -4.70 | 0.32 | 5.9 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 437 | 2012 | -17.43% | -83.4% | 15.2% | -5.47 | 0.40 | 82.9 | 3470.84 / 3488.40 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 437 | 10 | -0.333 | [-1.645, 0.568] | -0.44% | -0.00000 | -0.002 | -0.00001 |
| stressed | 437 | 10 | -0.770 | [-2.111, 0.191] | -7.05% | -0.00004 | -0.030 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-25T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 83.9 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
