# Paper sizing experiment PS1

Generated 2026-12-05T00:26:17.889Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-05T00:26:13.294Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1926 physical; 1926 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 63.02 days; 379 scheduled decisions; coverage 84.7%; execution delay after the 4H close: median 22.5 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 320 closed intervals over 1512.1 h; extended intervals 16.

Outcomes: executed 321; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 321

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 320 | 1512 | -18.01% | -115.0% | 18.6% | -6.17 | 0.33 | 2.6 | 47.66 / 47.66 | -18.59% | -2.23% | -1.29% |
| ordinary | VOL | 320 | 1512 | -17.00% | -108.0% | 17.3% | -6.24 | 0.37 | 6.8 | 122.18 / 122.18 | -17.78% | -2.08% | -1.16% |
| ordinary | B2 | 320 | 1512 | -17.76% | -113.3% | 16.0% | -7.09 | 0.46 | 96.7 | 1760.34 / 1760.34 | -19.21% | -2.24% | -1.14% |
| stressed | FIXED | 320 | 1512 | -18.04% | -115.3% | 18.6% | -6.19 | 0.33 | 2.6 | 86.66 / 86.66 | -18.60% | -2.23% | -1.29% |
| stressed | VOL | 320 | 1512 | -17.09% | -108.6% | 17.3% | -6.27 | 0.37 | 6.8 | 222.01 / 222.01 | -17.83% | -2.08% | -1.16% |
| stressed | B2 | 320 | 1512 | -18.96% | -121.8% | 16.0% | -7.62 | 0.46 | 96.9 | 3143.80 / 3143.80 | -20.29% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 320 | 7 | -0.855 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -5.34% | -0.00003 | -0.021 | 0.00001 |
| stressed | 320 | 7 | -1.355 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -13.21% | -0.00007 | -0.051 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-05T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 63.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
