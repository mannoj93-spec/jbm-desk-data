# Paper sizing experiment PS1

Generated 2026-12-15T08:27:21.179Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-15T08:27:12.673Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 2286 physical; 2286 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 73.35 days; 441 scheduled decisions; coverage 86.4%; execution delay after the 4H close: median 24.0 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 380 closed intervals over 1760.1 h; extended intervals 18.

Outcomes: executed 381; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 46

Execution states: completed 381

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 380 | 1760 | -18.71% | -103.1% | 19.5% | -5.29 | 0.33 | 2.3 | 47.66 / 47.66 | -20.31% | -2.23% | -1.26% |
| ordinary | VOL | 380 | 1760 | -18.15% | -99.7% | 16.5% | -6.04 | 0.34 | 6.7 | 137.09 / 137.09 | -18.91% | -2.08% | -1.10% |
| ordinary | B2 | 380 | 1760 | -18.18% | -99.9% | 15.5% | -6.43 | 0.42 | 88.1 | 1830.87 / 1830.87 | -20.07% | -2.24% | -1.08% |
| stressed | FIXED | 380 | 1760 | -18.74% | -103.3% | 19.5% | -5.30 | 0.33 | 2.3 | 86.66 / 86.66 | -20.32% | -2.23% | -1.27% |
| stressed | VOL | 380 | 1760 | -18.24% | -100.3% | 16.5% | -6.08 | 0.34 | 6.7 | 249.10 / 249.10 | -18.97% | -2.08% | -1.10% |
| stressed | B2 | 380 | 1760 | -19.43% | -107.5% | 15.5% | -6.93 | 0.42 | 88.3 | 3269.97 / 3269.97 | -21.14% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 380 | 9 | -0.391 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -0.22% | -0.00000 | -0.001 | 0.00002 |
| stressed | 380 | 9 | -0.849 | unavailable: 9 complete block(s) of 42 intervals; PS1 needs 10 | -7.25% | -0.00004 | -0.029 | -0.00002 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-15T08:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 73.4 days, 9 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
