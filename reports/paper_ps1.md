# Paper sizing experiment PS1

Generated 2026-12-06T16:25:57.475Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-06T16:25:50.329Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1986 physical; 1986 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 64.68 days; 389 scheduled decisions; coverage 85.1%; execution delay after the 4H close: median 22.7 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 330 closed intervals over 1552.1 h; extended intervals 16.

Outcomes: executed 331; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 331

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 330 | 1552 | -17.11% | -105.9% | 19.6% | -5.39 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 330 | 1552 | -16.85% | -104.1% | 17.4% | -5.99 | 0.36 | 6.9 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 330 | 1552 | -17.25% | -106.9% | 16.2% | -6.61 | 0.45 | 94.9 | 1766.37 / 1771.43 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 330 | 1552 | -17.15% | -106.2% | 19.6% | -5.41 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 330 | 1552 | -16.94% | -104.8% | 17.4% | -6.02 | 0.36 | 6.9 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 330 | 1552 | -18.46% | -115.2% | 16.2% | -7.13 | 0.45 | 95.1 | 3154.60 / 3163.59 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 330 | 7 | -0.625 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -2.73% | -0.00001 | -0.011 | -0.00001 |
| stressed | 330 | 7 | -1.106 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -10.41% | -0.00006 | -0.040 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-06T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 64.7 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
