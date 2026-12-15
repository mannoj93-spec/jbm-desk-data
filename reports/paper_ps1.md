# Paper sizing experiment PS1

Generated 2026-12-15T00:27:34.003Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-15T00:27:28.152Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2274 physical; 2274 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 73.02 days; 439 scheduled decisions; coverage 86.3%; execution delay after the 4H close: median 23.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 378 closed intervals over 1752.1 h; extended intervals 18.

Outcomes: executed 379; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 379

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 378 | 1752 | -17.74% | -97.7% | 19.4% | -5.02 | 0.33 | 2.3 | 47.66 / 47.66 | -20.31% | -2.23% | -1.29% |
| ordinary | VOL | 378 | 1752 | -17.45% | -95.9% | 16.5% | -5.82 | 0.34 | 6.7 | 137.09 / 137.09 | -18.75% | -2.08% | -1.13% |
| ordinary | B2 | 378 | 1752 | -17.61% | -96.8% | 15.5% | -6.24 | 0.42 | 88.1 | 1824.29 / 1830.87 | -20.07% | -2.24% | -1.10% |
| stressed | FIXED | 378 | 1752 | -17.78% | -97.9% | 19.4% | -5.04 | 0.33 | 2.3 | 86.66 / 86.66 | -20.32% | -2.23% | -1.29% |
| stressed | VOL | 378 | 1752 | -17.55% | -96.5% | 16.5% | -5.85 | 0.34 | 6.7 | 249.10 / 249.10 | -18.80% | -2.08% | -1.13% |
| stressed | B2 | 378 | 1752 | -18.85% | -104.5% | 15.5% | -6.73 | 0.42 | 88.3 | 3258.19 / 3269.97 | -21.14% | -2.25% | -1.11% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 378 | 9 | -0.419 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.95% | -0.00001 | -0.004 | 0.00000 |
| stressed | 378 | 9 | -0.876 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.99% | -0.00004 | -0.032 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-15T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 73.0 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
