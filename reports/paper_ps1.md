# Paper sizing experiment PS1

Generated 2026-12-07T09:08:17.801Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-07T08:27:05.331Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2010 physical; 2010 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 65.38 days; 393 scheduled decisions; coverage 85.2%; execution delay after the 4H close: median 22.8 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 334 closed intervals over 1568.1 h; extended intervals 16.

Outcomes: executed 335; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 335

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 334 | 1568 | -16.34% | -99.6% | 19.6% | -5.08 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 334 | 1568 | -16.55% | -101.1% | 17.3% | -5.84 | 0.36 | 6.9 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 334 | 1568 | -16.98% | -104.0% | 16.1% | -6.46 | 0.45 | 94.3 | 1771.43 / 1771.43 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 334 | 1568 | -16.37% | -99.9% | 19.6% | -5.09 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 334 | 1568 | -16.65% | -101.7% | 17.3% | -5.87 | 0.36 | 6.9 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 334 | 1568 | -18.20% | -112.2% | 16.1% | -6.98 | 0.45 | 94.5 | 3163.59 / 3163.59 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 334 | 7 | -0.622 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -2.87% | -0.00002 | -0.011 | -0.00002 |
| stressed | 334 | 7 | -1.101 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -10.49% | -0.00006 | -0.041 | -0.00007 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-07T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 65.4 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
