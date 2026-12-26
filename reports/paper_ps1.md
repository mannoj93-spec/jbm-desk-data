# Paper sizing experiment PS1

Generated 2026-12-26T20:54:08.778Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-26T20:43:56.688Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2664 physical; 2664 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 84.87 days; 510 scheduled decisions; coverage 87.1%; execution delay after the 4H close: median 25.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 443 closed intervals over 2036.4 h; extended intervals 24.

Outcomes: executed 444; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 52

Execution states: completed 444

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 443 | 2036 | -15.64% | -73.1% | 19.4% | -3.76 | 0.32 | 2.0 | 47.66 / 47.66 | -20.31% | -2.23% | -1.21% |
| ordinary | VOL | 443 | 2036 | -15.93% | -74.6% | 16.2% | -4.62 | 0.32 | 5.9 | 137.09 / 137.09 | -19.41% | -2.08% | -1.05% |
| ordinary | B2 | 443 | 2036 | -15.97% | -74.9% | 15.2% | -4.93 | 0.40 | 82.7 | 1971.28 / 1971.28 | -20.07% | -2.24% | -1.02% |
| stressed | FIXED | 443 | 2036 | -15.67% | -73.3% | 19.4% | -3.77 | 0.32 | 2.0 | 86.66 / 86.66 | -20.32% | -2.23% | -1.21% |
| stressed | VOL | 443 | 2036 | -16.03% | -75.1% | 16.2% | -4.65 | 0.32 | 5.9 | 249.10 / 249.10 | -19.47% | -2.08% | -1.05% |
| stressed | B2 | 443 | 2036 | -17.36% | -82.0% | 15.2% | -5.40 | 0.40 | 83.0 | 3511.09 / 3511.09 | -21.14% | -2.25% | -1.02% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 443 | 10 | -0.308 | [-1.613, 0.568] | -0.24% | -0.00000 | -0.001 | -0.00001 |
| stressed | 443 | 10 | -0.748 | [-2.093, 0.216] | -6.86% | -0.00004 | -0.029 | -0.00005 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-26T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 84.9 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
