# Paper sizing experiment PS1

Generated 2026-12-23T20:26:12.501Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-23T20:26:04.277Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2568 physical; 2568 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 81.85 days; 492 scheduled decisions; coverage 87.0%; execution delay after the 4H close: median 24.8 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 427 closed intervals over 1964.1 h; extended intervals 22.

Outcomes: executed 428; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 50

Execution states: completed 428

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 427 | 1964 | -16.91% | -82.6% | 19.6% | -4.22 | 0.32 | 2.1 | 47.66 / 47.66 | -20.31% | -2.23% | -1.23% |
| ordinary | VOL | 427 | 1964 | -16.85% | -82.3% | 16.3% | -5.04 | 0.33 | 6.1 | 137.09 / 137.09 | -19.41% | -2.08% | -1.06% |
| ordinary | B2 | 427 | 1964 | -16.95% | -82.8% | 15.3% | -5.41 | 0.40 | 83.7 | 1929.63 / 1929.63 | -20.07% | -2.24% | -1.04% |
| stressed | FIXED | 427 | 1964 | -16.94% | -82.8% | 19.6% | -4.23 | 0.32 | 2.1 | 86.66 / 86.66 | -20.32% | -2.23% | -1.23% |
| stressed | VOL | 427 | 1964 | -16.95% | -82.8% | 16.3% | -5.07 | 0.33 | 6.1 | 249.10 / 249.10 | -19.47% | -2.08% | -1.06% |
| stressed | B2 | 427 | 1964 | -18.28% | -90.0% | 15.3% | -5.88 | 0.40 | 83.9 | 3436.60 / 3436.60 | -21.14% | -2.25% | -1.04% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 427 | 10 | -0.367 | [-1.688, 0.577] | -0.54% | -0.00000 | -0.002 | -0.00000 |
| stressed | 427 | 10 | -0.807 | [-2.172, 0.214] | -7.22% | -0.00004 | -0.030 | -0.00004 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-23T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 81.9 days, 10 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
