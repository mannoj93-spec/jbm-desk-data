# Paper sizing experiment PS1

Generated 2026-12-17T00:27:21.457Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-17T00:27:14.596Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2346 physical; 2346 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 75.02 days; 451 scheduled decisions; coverage 86.7%; execution delay after the 4H close: median 24.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 390 closed intervals over 1800.1 h; extended intervals 18.

Outcomes: executed 391; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 391

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 390 | 1800 | -18.74% | -101.0% | 19.8% | -5.11 | 0.32 | 2.3 | 47.66 / 47.66 | -20.31% | -2.23% | -1.28% |
| ordinary | VOL | 390 | 1800 | -18.17% | -97.6% | 16.6% | -5.87 | 0.34 | 6.6 | 137.09 / 137.09 | -19.41% | -2.08% | -1.10% |
| ordinary | B2 | 390 | 1800 | -18.10% | -97.1% | 15.5% | -6.26 | 0.42 | 87.1 | 1846.03 / 1846.03 | -20.07% | -2.24% | -1.08% |
| stressed | FIXED | 390 | 1800 | -18.77% | -101.2% | 19.8% | -5.12 | 0.32 | 2.3 | 86.66 / 86.66 | -20.32% | -2.23% | -1.28% |
| stressed | VOL | 390 | 1800 | -18.26% | -98.1% | 16.6% | -5.91 | 0.34 | 6.6 | 249.10 / 249.10 | -19.47% | -2.08% | -1.10% |
| stressed | B2 | 390 | 1800 | -19.35% | -104.7% | 15.5% | -6.74 | 0.42 | 87.3 | 3297.12 / 3297.12 | -21.14% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 390 | 9 | -0.383 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | 0.41% | 0.00000 | 0.002 | 0.00002 |
| stressed | 390 | 9 | -0.835 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -6.54% | -0.00003 | -0.026 | -0.00002 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-17T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 75.0 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
