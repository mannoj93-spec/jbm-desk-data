# Paper sizing experiment PS1

Generated 2026-12-26T08:32:05.566Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-26T08:31:57.934Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2646 physical; 2646 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 84.36 days; 507 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.9 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 440 closed intervals over 2024.2 h; extended intervals 24.

Outcomes: executed 441; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 441

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 440 | 2024 | -15.79% | -74.4% | 19.5% | -3.81 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 440 | 2024 | -16.04% | -75.7% | 16.2% | -4.67 | 0.32 | 5.9 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 440 | 2024 | -16.15% | -76.2% | 15.2% | -5.00 | 0.40 | 82.6 | 1958.58 / 1965.97 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 440 | 2024 | -15.83% | -74.6% | 19.5% | -3.82 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 440 | 2024 | -16.14% | -76.2% | 16.2% | -4.70 | 0.32 | 5.9 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 440 | 2024 | -17.52% | -83.4% | 15.2% | -5.47 | 0.40 | 82.9 | 3488.40 / 3501.60 | -21.14% | -2.25% | -1.02% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 440 | 10 | -0.334 | [-1.631, 0.580] | -0.57% | -0.00000 | -0.002 | -0.00001 |
| stressed | 440 | 10 | -0.771 | [-2.118, 0.226] | -7.18% | -0.00004 | -0.030 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-26T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 84.4 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
