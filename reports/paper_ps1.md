# Paper sizing experiment PS1

Generated 2026-12-06T01:57:45.768Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-06T00:26:03.318Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1962 physical; 1962 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 64.08 days; 385 scheduled decisions; coverage 84.9%; execution delay after the 4H close: median 22.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 326 closed intervals over 1536.1 h; extended intervals 16.

Outcomes: executed 327; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 327

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 326 | 1536 | -19.15% | -121.2% | 19.2% | -6.31 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 326 | 1536 | -17.63% | -110.6% | 17.4% | -6.36 | 0.37 | 7.0 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 326 | 1536 | -18.32% | -115.4% | 16.1% | -7.19 | 0.46 | 95.7 | 1766.37 / 1766.37 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 326 | 1536 | -19.18% | -121.5% | 19.2% | -6.32 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 326 | 1536 | -17.72% | -111.2% | 17.4% | -6.39 | 0.37 | 7.0 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 326 | 1536 | -19.52% | -123.8% | 16.1% | -7.71 | 0.46 | 95.9 | 3154.60 / 3154.60 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 326 | 7 | -0.830 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -4.86% | -0.00003 | -0.019 | 0.00003 |
| stressed | 326 | 7 | -1.320 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.62% | -0.00007 | -0.049 | -0.00001 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-06T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 64.1 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
