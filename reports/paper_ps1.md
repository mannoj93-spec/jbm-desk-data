# Paper sizing experiment PS1

Generated 2026-12-02T12:27:00.804Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-02T12:26:56.216Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1836 physical; 1836 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 60.52 days; 364 scheduled decisions; coverage 84.1%; execution delay after the 4H close: median 22.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 305 closed intervals over 1452.1 h; extended intervals 16.

Outcomes: executed 306; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 306

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 305 | 1452 | -10.37% | -66.1% | 14.3% | -4.62 | 0.33 | 2.4 | 42.58 / 42.58 | -13.01% | -1.73% | -0.90% |
| ordinary | VOL | 305 | 1452 | -11.68% | -74.9% | 15.2% | -4.93 | 0.38 | 6.4 | 110.14 / 110.14 | -14.01% | -2.00% | -0.98% |
| ordinary | B2 | 305 | 1452 | -13.85% | -89.9% | 15.1% | -5.97 | 0.47 | 99.2 | 1743.70 / 1743.70 | -16.76% | -2.24% | -1.07% |
| stressed | FIXED | 305 | 1452 | -10.41% | -66.3% | 14.3% | -4.63 | 0.33 | 2.4 | 77.42 / 77.42 | -13.02% | -1.73% | -0.90% |
| stressed | VOL | 305 | 1452 | -11.76% | -75.5% | 15.2% | -4.97 | 0.38 | 6.4 | 200.14 / 200.14 | -14.06% | -2.00% | -0.98% |
| stressed | B2 | 305 | 1452 | -15.09% | -98.7% | 15.1% | -6.56 | 0.47 | 99.4 | 3113.99 / 3113.99 | -17.75% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 305 | 7 | -1.041 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.02% | -0.00008 | -0.067 | -0.00013 |
| stressed | 305 | 7 | -1.587 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.19% | -0.00013 | -0.103 | -0.00018 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-02T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 60.5 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
