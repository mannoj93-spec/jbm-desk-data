# Paper sizing experiment PS1

Generated 2026-12-12T12:26:27.561Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-12T12:26:22.803Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2190 physical; 2190 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 70.52 days; 424 scheduled decisions; coverage 86.1%; execution delay after the 4H close: median 23.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 364 closed intervals over 1692.1 h; extended intervals 17.

Outcomes: executed 365; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 365

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 364 | 1692 | -16.64% | -94.2% | 19.6% | -4.80 | 0.33 | 2.4 | 47.66 / 47.66 | -20.31% | -2.23% | -1.29% |
| ordinary | VOL | 364 | 1692 | -16.67% | -94.4% | 16.7% | -5.65 | 0.34 | 6.4 | 127.10 / 127.10 | -18.75% | -2.08% | -1.13% |
| ordinary | B2 | 364 | 1692 | -16.71% | -94.6% | 15.6% | -6.05 | 0.43 | 90.4 | 1814.39 / 1814.39 | -20.07% | -2.24% | -1.10% |
| stressed | FIXED | 364 | 1692 | -16.68% | -94.5% | 19.6% | -4.81 | 0.33 | 2.4 | 86.66 / 86.66 | -20.32% | -2.23% | -1.29% |
| stressed | VOL | 364 | 1692 | -16.76% | -95.0% | 16.7% | -5.68 | 0.34 | 6.4 | 230.93 / 230.93 | -18.80% | -2.08% | -1.13% |
| stressed | B2 | 364 | 1692 | -17.96% | -102.5% | 15.6% | -6.55 | 0.43 | 90.6 | 3240.47 / 3240.47 | -21.14% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 364 | 8 | -0.404 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -0.23% | -0.00000 | -0.001 | -0.00000 |
| stressed | 364 | 8 | -0.873 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -7.51% | -0.00004 | -0.030 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-12T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 70.5 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
