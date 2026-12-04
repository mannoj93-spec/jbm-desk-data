# Paper sizing experiment PS1

Generated 2026-12-04T23:36:29.158Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-04T20:26:00.718Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1920 physical; 1920 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 62.98 days; 378 scheduled decisions; coverage 84.7%; execution delay after the 4H close: median 22.5 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 319 closed intervals over 1508.1 h; extended intervals 16.

Outcomes: executed 320; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 320

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 319 | 1508 | -16.36% | -103.8% | 18.0% | -5.78 | 0.33 | 2.6 | 47.66 / 47.66 | -16.96% | -2.23% | -1.24% |
| ordinary | VOL | 319 | 1508 | -16.07% | -101.8% | 17.1% | -5.95 | 0.37 | 6.8 | 122.18 / 122.18 | -16.85% | -2.08% | -1.16% |
| ordinary | B2 | 319 | 1508 | -17.25% | -110.0% | 15.9% | -6.90 | 0.46 | 96.9 | 1760.34 / 1760.34 | -18.71% | -2.24% | -1.17% |
| stressed | FIXED | 319 | 1508 | -16.40% | -104.0% | 18.0% | -5.79 | 0.33 | 2.6 | 86.66 / 86.66 | -16.97% | -2.23% | -1.24% |
| stressed | VOL | 319 | 1508 | -16.16% | -102.4% | 17.1% | -5.98 | 0.37 | 6.8 | 222.01 / 222.01 | -16.91% | -2.08% | -1.16% |
| stressed | B2 | 319 | 1508 | -18.46% | -118.5% | 15.9% | -7.44 | 0.46 | 97.1 | 3143.80 / 3143.80 | -19.80% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 319 | 7 | -0.957 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -8.24% | -0.00004 | -0.033 | -0.00003 |
| stressed | 319 | 7 | -1.459 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -16.13% | -0.00009 | -0.064 | -0.00008 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-04T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 63.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
