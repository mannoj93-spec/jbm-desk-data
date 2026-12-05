# Paper sizing experiment PS1

Generated 2026-12-05T20:25:39.735Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-05T20:25:34.459Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1956 physical; 1956 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 63.85 days; 384 scheduled decisions; coverage 84.9%; execution delay after the 4H close: median 22.6 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 325 closed intervals over 1532.1 h; extended intervals 16.

Outcomes: executed 326; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 326

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 325 | 1532 | -19.02% | -120.6% | 19.2% | -6.27 | 0.33 | 2.6 | 47.66 / 47.66 | -20.31% | -2.23% | -1.36% |
| ordinary | VOL | 325 | 1532 | -17.57% | -110.5% | 17.4% | -6.34 | 0.37 | 6.7 | 122.18 / 127.10 | -18.75% | -2.08% | -1.18% |
| ordinary | B2 | 325 | 1532 | -18.26% | -115.3% | 16.1% | -7.16 | 0.46 | 96.0 | 1766.37 / 1766.37 | -20.07% | -2.24% | -1.16% |
| stressed | FIXED | 325 | 1532 | -19.05% | -120.9% | 19.2% | -6.28 | 0.33 | 2.6 | 86.66 / 86.66 | -20.32% | -2.23% | -1.36% |
| stressed | VOL | 325 | 1532 | -17.66% | -111.1% | 17.4% | -6.37 | 0.37 | 6.8 | 222.01 / 230.93 | -18.80% | -2.08% | -1.18% |
| stressed | B2 | 325 | 1532 | -19.45% | -123.7% | 16.1% | -7.69 | 0.46 | 96.1 | 3154.60 / 3154.60 | -21.14% | -2.25% | -1.16% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 325 | 7 | -0.823 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -4.77% | -0.00003 | -0.019 | 0.00003 |
| stressed | 325 | 7 | -1.315 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.58% | -0.00007 | -0.049 | -0.00002 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-05T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 63.9 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
