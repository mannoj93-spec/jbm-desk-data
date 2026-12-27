# Paper sizing experiment PS1

Generated 2026-12-27T16:35:40.574Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-27T16:35:33.189Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2688 physical; 2688 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 85.69 days; 515 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 25.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 447 closed intervals over 2056.3 h; extended intervals 25.

Outcomes: executed 448; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 448

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 447 | 2056 | -15.40% | -71.2% | 19.4% | -3.68 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 447 | 2056 | -15.76% | -73.0% | 16.1% | -4.54 | 0.32 | 5.8 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 447 | 2056 | -15.76% | -73.0% | 15.2% | -4.82 | 0.40 | 82.5 | 1982.02 / 1982.02 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 447 | 2056 | -15.44% | -71.4% | 19.4% | -3.69 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 447 | 2056 | -15.86% | -73.6% | 16.1% | -4.57 | 0.32 | 5.8 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 447 | 2056 | -17.15% | -80.2% | 15.2% | -5.29 | 0.40 | 82.7 | 3530.31 / 3530.31 | -21.14% | -2.25% | -1.02% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 447 | 10 | -0.281 | [-1.628, 0.562] | 0.01% | 0.00000 | 0.000 | -0.00001 |
| stressed | 447 | 10 | -0.721 | [-2.099, 0.217] | -6.59% | -0.00003 | -0.028 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-27T16:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 85.7 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
