# Paper sizing experiment PS1

Generated 2026-12-18T06:07:56.520Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-18T04:26:30.020Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2388 physical; 2388 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 76.26 days; 458 scheduled decisions; coverage 86.9%; execution delay after the 4H close: median 24.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 397 closed intervals over 1828.1 h; extended intervals 18.

Outcomes: executed 398; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 398

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 397 | 1828 | -18.27% | -96.7% | 19.8% | -4.88 | 0.32 | 2.2 | 47.66 / 47.66 | -20.31% | -2.23% | -1.28% |
| ordinary | VOL | 397 | 1828 | -17.83% | -94.1% | 16.6% | -5.67 | 0.33 | 6.5 | 137.09 / 137.09 | -19.41% | -2.08% | -1.10% |
| ordinary | B2 | 397 | 1828 | -17.88% | -94.4% | 15.5% | -6.09 | 0.41 | 86.5 | 1870.45 / 1870.45 | -20.07% | -2.24% | -1.08% |
| stressed | FIXED | 397 | 1828 | -18.30% | -96.9% | 19.8% | -4.89 | 0.32 | 2.2 | 86.66 / 86.66 | -20.32% | -2.23% | -1.28% |
| stressed | VOL | 397 | 1828 | -17.93% | -94.7% | 16.6% | -5.70 | 0.33 | 6.5 | 249.10 / 249.10 | -19.47% | -2.08% | -1.10% |
| stressed | B2 | 397 | 1828 | -19.15% | -101.9% | 15.5% | -6.57 | 0.41 | 86.7 | 3330.69 / 3330.69 | -21.14% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 397 | 9 | -0.419 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.30% | -0.00000 | -0.001 | 0.00001 |
| stressed | 397 | 9 | -0.868 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.21% | -0.00004 | -0.029 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-18T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 76.3 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
