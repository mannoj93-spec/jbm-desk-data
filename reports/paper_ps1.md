# Paper sizing experiment PS1

Generated 2026-12-05T08:26:42.333Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-05T08:26:36.124Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1938 physical; 1938 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 63.35 days; 381 scheduled decisions; coverage 84.8%; execution delay after the 4H close: median 22.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 322 closed intervals over 1520.1 h; extended intervals 16.

Outcomes: executed 323; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 323

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 322 | 1520 | -18.21% | -115.9% | 18.6% | -6.23 | 0.33 | 2.6 | 47.66 / 47.66 | -18.88% | -2.23% | -1.29% |
| ordinary | VOL | 322 | 1520 | -17.12% | -108.2% | 17.3% | -6.27 | 0.37 | 6.8 | 122.18 / 122.18 | -17.94% | -2.08% | -1.16% |
| ordinary | B2 | 322 | 1520 | -17.83% | -113.1% | 15.9% | -7.10 | 0.46 | 96.3 | 1760.34 / 1766.37 | -19.29% | -2.24% | -1.14% |
| stressed | FIXED | 322 | 1520 | -18.25% | -116.1% | 18.6% | -6.24 | 0.33 | 2.6 | 86.66 / 86.66 | -18.89% | -2.23% | -1.29% |
| stressed | VOL | 322 | 1520 | -17.20% | -108.8% | 17.3% | -6.30 | 0.37 | 6.8 | 222.01 / 222.01 | -17.99% | -2.08% | -1.16% |
| stressed | B2 | 322 | 1520 | -19.02% | -121.6% | 15.9% | -7.63 | 0.46 | 96.4 | 3143.80 / 3154.60 | -20.38% | -2.25% | -1.14% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 322 | 7 | -0.836 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -4.95% | -0.00003 | -0.019 | 0.00001 |
| stressed | 322 | 7 | -1.335 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.79% | -0.00007 | -0.050 | -0.00003 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-05T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 63.4 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
