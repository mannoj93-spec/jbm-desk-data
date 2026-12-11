# Paper sizing experiment PS1

Generated 2026-12-11T16:26:12.709Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-11T16:26:06.138Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2160 physical; 2160 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 69.68 days; 419 scheduled decisions; coverage 85.9%; execution delay after the 4H close: median 23.5 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 359 closed intervals over 1672.1 h; extended intervals 17.

Outcomes: executed 360; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 360

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 359 | 1672 | -17.11% | -98.3% | 19.7% | -4.99 | 0.33 | 2.4 | 47.66 / 47.66 | -20.31% | -2.23% | -1.33% |
| ordinary | VOL | 359 | 1672 | -16.85% | -96.7% | 16.8% | -5.75 | 0.35 | 6.5 | 127.10 / 127.10 | -18.75% | -2.08% | -1.15% |
| ordinary | B2 | 359 | 1672 | -17.05% | -97.9% | 15.7% | -6.23 | 0.43 | 90.5 | 1797.18 / 1797.18 | -20.07% | -2.24% | -1.13% |
| stressed | FIXED | 359 | 1672 | -17.15% | -98.6% | 19.7% | -5.00 | 0.33 | 2.4 | 86.66 / 86.66 | -20.32% | -2.23% | -1.33% |
| stressed | VOL | 359 | 1672 | -16.94% | -97.3% | 16.8% | -5.78 | 0.35 | 6.5 | 230.93 / 230.93 | -18.80% | -2.08% | -1.15% |
| stressed | B2 | 359 | 1672 | -18.28% | -105.8% | 15.7% | -6.73 | 0.43 | 90.7 | 3209.65 / 3209.65 | -21.14% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 359 | 8 | -0.483 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -1.24% | -0.00001 | -0.005 | 0.00000 |
| stressed | 359 | 8 | -0.950 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -8.53% | -0.00005 | -0.034 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-11T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 69.7 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
