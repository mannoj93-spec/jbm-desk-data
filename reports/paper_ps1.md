# Paper sizing experiment PS1

Generated 2026-12-06T13:07:10.538Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-06T12:24:43.105Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1980 physical; 1980 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 64.55 days; 388 scheduled decisions; coverage 85.0%; execution delay after the 4H close: median 22.7 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 329 closed intervals over 1548.1 h; extended intervals 16.

Outcomes: executed 330; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 330

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 329 | 1548 | -17.91% | -111.7% | 19.5% | -5.73 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 329 | 1548 | -17.15% | -106.5% | 17.4% | -6.13 | 0.37 | 7.0 | 127.10 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 329 | 1548 | -17.67% | -110.0% | 16.1% | -6.83 | 0.45 | 95.1 | 1766.37 / 1766.37 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 329 | 1548 | -17.94% | -111.9% | 19.5% | -5.74 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 329 | 1548 | -17.24% | -107.1% | 17.4% | -6.16 | 0.37 | 7.0 | 230.93 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 329 | 1548 | -18.87% | -118.4% | 16.1% | -7.34 | 0.45 | 95.3 | 3154.60 / 3154.60 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 329 | 7 | -0.701 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -3.55% | -0.00002 | -0.014 | 0.00001 |
| stressed | 329 | 7 | -1.184 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -11.25% | -0.00006 | -0.044 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-06T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 64.5 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
