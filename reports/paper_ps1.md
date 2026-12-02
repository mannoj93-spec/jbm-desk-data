# Paper sizing experiment PS1

Generated 2026-12-02T00:40:28.894Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-02T00:40:23.901Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1818 physical; 1818 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 60.03 days; 361 scheduled decisions; coverage 83.9%; execution delay after the 4H close: median 22.2 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 302 closed intervals over 1440.3 h; extended intervals 16.

Outcomes: executed 303; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 303

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 302 | 1440 | -10.55% | -67.8% | 14.4% | -4.72 | 0.33 | 2.5 | 42.58 / 42.58 | -13.01% | -1.73% | -0.90% |
| ordinary | VOL | 302 | 1440 | -11.82% | -76.5% | 15.3% | -5.01 | 0.38 | 6.4 | 110.14 / 110.14 | -14.01% | -2.00% | -0.98% |
| ordinary | B2 | 302 | 1440 | -13.97% | -91.5% | 15.1% | -6.05 | 0.47 | 99.5 | 1736.56 / 1736.56 | -16.76% | -2.24% | -1.07% |
| stressed | FIXED | 302 | 1440 | -10.59% | -68.1% | 14.4% | -4.74 | 0.33 | 2.5 | 77.42 / 77.42 | -13.02% | -1.73% | -0.90% |
| stressed | VOL | 302 | 1440 | -11.90% | -77.0% | 15.3% | -5.05 | 0.38 | 6.4 | 200.14 / 200.14 | -14.06% | -2.00% | -0.98% |
| stressed | B2 | 302 | 1440 | -15.20% | -100.3% | 15.1% | -6.64 | 0.47 | 99.7 | 3101.19 / 3101.19 | -17.75% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 302 | 7 | -1.041 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.06% | -0.00008 | -0.067 | -0.00013 |
| stressed | 302 | 7 | -1.587 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.25% | -0.00013 | -0.103 | -0.00018 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-02T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 60.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
