# Paper sizing experiment PS1

Generated 2026-12-29T20:34:01.848Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-29T20:33:52.590Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2766 physical; 2766 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 87.86 days; 528 scheduled decisions; coverage 87.3%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 460 closed intervals over 2108.2 h; extended intervals 25.

Outcomes: executed 461; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 461

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 460 | 2108 | -16.48% | -74.8% | 19.3% | -3.89 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 460 | 2108 | -16.54% | -75.1% | 16.0% | -4.70 | 0.32 | 5.7 | 137.09 / 137.09 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 460 | 2108 | -16.73% | -76.1% | 15.1% | -5.04 | 0.39 | 81.2 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 460 | 2108 | -16.52% | -75.0% | 19.3% | -3.89 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 460 | 2108 | -16.64% | -75.6% | 16.0% | -4.73 | 0.32 | 5.7 | 249.10 / 249.10 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 460 | 2108 | -18.12% | -83.1% | 15.1% | -5.50 | 0.39 | 81.4 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 460 | 10 | -0.337 | [-1.548, 0.590] | -0.95% | -0.00000 | -0.004 | -0.00001 |
| stressed | 460 | 10 | -0.771 | [-2.026, 0.235] | -7.44% | -0.00004 | -0.032 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-29T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 87.9 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
