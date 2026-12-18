# Paper sizing experiment PS1

Generated 2026-12-18T20:32:30.593Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-18T20:32:24.373Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2412 physical; 2412 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 76.86 days; 462 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 401 closed intervals over 1844.2 h; extended intervals 18.

Outcomes: executed 402; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 402

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 401 | 1844 | -17.74% | -92.7% | 19.8% | -4.69 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.25% |
| ordinary | VOL | 401 | 1844 | -17.45% | -91.1% | 16.6% | -5.50 | 0.33 | 6.4 | 137.09 / 137.09 | -19.41% | -2.08% | -1.08% |
| ordinary | B2 | 401 | 1844 | -17.59% | -91.9% | 15.5% | -5.95 | 0.41 | 85.8 | 1870.45 / 1870.45 | -20.07% | -2.24% | -1.06% |
| stressed | FIXED | 401 | 1844 | -17.77% | -93.0% | 19.8% | -4.70 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.25% |
| stressed | VOL | 401 | 1844 | -17.54% | -91.6% | 16.6% | -5.53 | 0.33 | 6.4 | 249.10 / 249.10 | -19.47% | -2.08% | -1.08% |
| stressed | B2 | 401 | 1844 | -18.86% | -99.3% | 15.5% | -6.42 | 0.41 | 86.0 | 3330.69 / 3330.69 | -21.14% | -2.25% | -1.06% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 401 | 9 | -0.446 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.82% | -0.00000 | -0.003 | 0.00000 |
| stressed | 401 | 9 | -0.892 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.66% | -0.00004 | -0.031 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-18T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 76.9 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
