# Paper sizing experiment PS1

Generated 2026-12-09T20:24:56.574Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-09T20:24:48.503Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2094 physical; 2094 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 67.85 days; 408 scheduled decisions; coverage 85.5%; execution delay after the 4H close: median 23.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 348 closed intervals over 1628.1 h; extended intervals 17.

Outcomes: executed 349; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 45

Execution states: completed 349

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 348 | 1628 | -15.54% | -90.9% | 19.8% | -4.59 | 0.33 | 2.5 | 47.66 / 47.66 | -20.31% | -2.23% | -1.33% |
| ordinary | VOL | 348 | 1628 | -16.25% | -95.4% | 17.1% | -5.59 | 0.35 | 6.7 | 127.10 / 127.10 | -18.75% | -2.08% | -1.15% |
| ordinary | B2 | 348 | 1628 | -16.36% | -96.1% | 15.9% | -6.04 | 0.44 | 92.0 | 1786.19 / 1791.79 | -20.07% | -2.24% | -1.13% |
| stressed | FIXED | 348 | 1628 | -15.58% | -91.1% | 19.8% | -4.60 | 0.33 | 2.5 | 86.66 / 86.66 | -20.32% | -2.23% | -1.33% |
| stressed | VOL | 348 | 1628 | -16.34% | -96.0% | 17.1% | -5.63 | 0.35 | 6.7 | 230.93 / 230.93 | -18.80% | -2.08% | -1.15% |
| stressed | B2 | 348 | 1628 | -17.60% | -104.1% | 15.9% | -6.54 | 0.44 | 92.2 | 3189.96 / 3199.98 | -21.14% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 348 | 8 | -0.446 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -0.70% | -0.00000 | -0.003 | -0.00003 |
| stressed | 348 | 8 | -0.916 | unavailable: 8 complete block(s) of 42 intervals; PS1 needs 10 | -8.13% | -0.00004 | -0.032 | -0.00007 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-09T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 67.9 days, 8 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
