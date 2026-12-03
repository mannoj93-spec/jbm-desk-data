# Paper sizing experiment PS1

Generated 2026-12-03T20:26:04.371Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-03T20:25:56.795Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1884 physical; 1884 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 61.85 days; 372 scheduled decisions; coverage 84.4%; execution delay after the 4H close: median 22.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 313 closed intervals over 1484.1 h; extended intervals 16.

Outcomes: executed 314; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 314

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 313 | 1484 | -13.93% | -88.5% | 16.6% | -5.33 | 0.33 | 2.7 | 47.66 / 47.66 | -14.75% | -2.23% | -1.11% |
| ordinary | VOL | 313 | 1484 | -14.70% | -93.8% | 16.8% | -5.59 | 0.37 | 6.9 | 122.18 / 122.18 | -15.87% | -2.08% | -1.13% |
| ordinary | B2 | 313 | 1484 | -16.54% | -106.7% | 15.9% | -6.70 | 0.47 | 98.0 | 1755.63 / 1755.63 | -18.10% | -2.24% | -1.17% |
| stressed | FIXED | 313 | 1484 | -13.97% | -88.8% | 16.6% | -5.34 | 0.33 | 2.7 | 86.66 / 86.66 | -14.76% | -2.23% | -1.11% |
| stressed | VOL | 313 | 1484 | -14.79% | -94.5% | 16.8% | -5.62 | 0.37 | 6.9 | 222.01 / 222.01 | -15.92% | -2.08% | -1.13% |
| stressed | B2 | 313 | 1484 | -17.75% | -115.3% | 15.9% | -7.24 | 0.47 | 98.2 | 3135.35 / 3135.35 | -19.20% | -2.25% | -1.18% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 313 | 7 | -1.111 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -12.88% | -0.00007 | -0.053 | -0.00010 |
| stressed | 313 | 7 | -1.619 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -20.88% | -0.00011 | -0.085 | -0.00014 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-03T20:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 61.9 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
