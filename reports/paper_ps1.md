# Paper sizing experiment PS1

Generated 2026-12-04T10:14:40.301Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-04T08:30:27.921Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1902 physical; 1902 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 62.43 days; 375 scheduled decisions; coverage 84.5%; execution delay after the 4H close: median 22.4 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 316 closed intervals over 1496.2 h; extended intervals 16.

Outcomes: executed 317; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 317

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 316 | 1496 | -15.25% | -96.9% | 17.0% | -5.71 | 0.33 | 2.7 | 47.66 / 47.66 | -15.85% | -2.23% | -1.16% |
| ordinary | VOL | 316 | 1496 | -15.44% | -98.2% | 16.8% | -5.83 | 0.37 | 6.9 | 122.18 / 122.18 | -16.23% | -2.08% | -1.13% |
| ordinary | B2 | 316 | 1496 | -16.91% | -108.5% | 15.9% | -6.82 | 0.46 | 97.6 | 1760.34 / 1760.34 | -18.37% | -2.24% | -1.17% |
| stressed | FIXED | 316 | 1496 | -15.28% | -97.1% | 17.0% | -5.72 | 0.33 | 2.7 | 86.66 / 86.66 | -15.86% | -2.23% | -1.16% |
| stressed | VOL | 316 | 1496 | -15.53% | -98.8% | 16.8% | -5.87 | 0.37 | 6.9 | 222.01 / 222.01 | -16.29% | -2.08% | -1.14% |
| stressed | B2 | 316 | 1496 | -18.12% | -117.0% | 15.9% | -7.36 | 0.46 | 97.8 | 3143.80 / 3143.80 | -19.46% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 316 | 7 | -0.991 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -10.24% | -0.00006 | -0.042 | -0.00006 |
| stressed | 316 | 7 | -1.498 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -18.20% | -0.00010 | -0.074 | -0.00011 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-04T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 62.4 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
