# Paper sizing experiment PS1

Generated 2027-01-01T12:49:10.319Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2027-01-01T12:34:36.471Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2856 physical; 2856 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 90.53 days; 544 scheduled decisions; coverage 87.5%; execution delay after the 4H close: median 25.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 475 closed intervals over 2172.2 h; extended intervals 26.

Outcomes: executed 476; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 54

Execution states: completed 476

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 475 | 2172 | -15.64% | -68.6% | 19.5% | -3.52 | 0.32 | 1.9 | 47.66 / 47.66 | -20.31% | -2.23% | -1.20% |
| ordinary | VOL | 475 | 2172 | -15.81% | -69.4% | 16.2% | -4.28 | 0.32 | 5.7 | 141.99 / 141.99 | -19.41% | -2.08% | -1.04% |
| ordinary | B2 | 475 | 2172 | -16.01% | -70.4% | 15.3% | -4.60 | 0.39 | 80.1 | 2024.56 / 2024.56 | -20.07% | -2.24% | -1.01% |
| stressed | FIXED | 475 | 2172 | -15.68% | -68.8% | 19.5% | -3.53 | 0.32 | 1.9 | 86.66 / 86.66 | -20.32% | -2.23% | -1.20% |
| stressed | VOL | 475 | 2172 | -15.92% | -69.9% | 16.2% | -4.31 | 0.32 | 5.7 | 257.99 / 257.99 | -19.47% | -2.08% | -1.04% |
| stressed | B2 | 475 | 2172 | -17.43% | -77.3% | 15.3% | -5.05 | 0.39 | 80.3 | 3606.34 / 3606.34 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 475 | 11 | -0.319 | [-1.504, 0.563] | -0.95% | -0.00000 | -0.004 | -0.00001 |
| stressed | 475 | 11 | -0.741 | [-1.973, 0.192] | -7.35% | -0.00004 | -0.032 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2027-01-01T12:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 90.5 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
