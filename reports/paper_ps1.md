# Paper sizing experiment PS1

Generated 2026-12-30T07:27:49.932Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-30T04:32:28.531Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2778 physical; 2778 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 88.31 days; 530 scheduled decisions; coverage 87.4%; execution delay after the 4H close: median 25.1 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 462 closed intervals over 2116.2 h; extended intervals 25.

Outcomes: executed 463; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 53

Execution states: completed 463

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 462 | 2116 | -16.47% | -74.5% | 19.2% | -3.87 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.19% |
| ordinary | VOL | 462 | 2116 | -16.55% | -74.9% | 15.9% | -4.70 | 0.32 | 5.9 | 141.99 / 141.99 | -19.41% | -2.08% | -1.03% |
| ordinary | B2 | 462 | 2116 | -16.72% | -75.7% | 15.1% | -5.03 | 0.39 | 80.9 | 1995.46 / 1995.46 | -20.07% | -2.24% | -1.00% |
| stressed | FIXED | 462 | 2116 | -16.51% | -74.7% | 19.2% | -3.88 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.19% |
| stressed | VOL | 462 | 2116 | -16.65% | -75.4% | 15.9% | -4.73 | 0.32 | 5.9 | 257.99 / 257.99 | -19.47% | -2.08% | -1.03% |
| stressed | B2 | 462 | 2116 | -18.11% | -82.7% | 15.1% | -5.49 | 0.39 | 81.1 | 3554.33 / 3554.33 | -21.14% | -2.25% | -1.01% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 462 | 11 | -0.330 | [-1.542, 0.591] | -0.85% | -0.00000 | -0.004 | -0.00001 |
| stressed | 462 | 11 | -0.762 | [-2.009, 0.243] | -7.30% | -0.00004 | -0.031 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-30T04:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 88.3 days, 11 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
