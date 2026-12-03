# Paper sizing experiment PS1

Generated 2026-12-03T00:25:36.905Z by ps1-job-3.2.0 (PS1 v3, protocol sha256 d0e8c837be9c); source cutoff 2026-12-03T00:25:29.561Z.

> PAPER SIZING EXPERIMENT - simulated fills on captured quotes. Tests position sizing only; it does not test direction, does not execute, and authorizes no entry.

**Status: collecting (descriptive)** · lifecycle active · evidence class: descriptive · integrity: ok

Retired before launch, zero observations: `desk/research/ps1/protocol_v2_retired.json` (be015545540d), `desk/research/ps1/protocol_v1_retired.json` (00acb5bcf3e8)

Ledger rows: 1854 physical; 1854 verified, 0 quarantined, 0 excluded, 0 in progress.

Launched at decision 2026-10-03T00:00:00Z; 61.02 days; 367 scheduled decisions; coverage 84.2%; execution delay after the 4H close: median 22.3 min, max 60.6 min.

Time accounting: elapsed hours between fills; 8760 h/yr; drift and variance rates per hour (protocol v3); no interpolation; the interval opened by the latest trade is pending. 308 closed intervals over 1464.1 h; extended intervals 16.

Outcomes: executed 309; missed: no run 6; missed: stale: processed after close + max_delay 8; no-rebalance: forecast unavailable 44

Execution states: completed 309

| scenario | arm | closed intervals | hours | net return | log return (ann.) | vol (ann.) | log-return Sharpe (ann.) | exposure | turnover (ann., closed) | costs closed / incl. open trade | max DD | worst (log) | ES5% (log) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ordinary | FIXED | 308 | 1464 | -10.79% | -68.3% | 14.3% | -4.78 | 0.33 | 2.4 | 42.58 / 42.58 | -13.01% | -1.73% | -0.90% |
| ordinary | VOL | 308 | 1464 | -11.99% | -76.4% | 15.1% | -5.05 | 0.38 | 6.3 | 110.14 / 110.14 | -14.01% | -2.00% | -0.98% |
| ordinary | B2 | 308 | 1464 | -14.24% | -91.9% | 15.0% | -6.12 | 0.47 | 98.5 | 1743.70 / 1743.70 | -16.76% | -2.24% | -1.07% |
| stressed | FIXED | 308 | 1464 | -10.82% | -68.5% | 14.3% | -4.80 | 0.33 | 2.4 | 77.42 / 77.42 | -13.02% | -1.73% | -0.90% |
| stressed | VOL | 308 | 1464 | -12.07% | -77.0% | 15.1% | -5.09 | 0.38 | 6.3 | 200.14 / 200.14 | -14.06% | -2.00% | -0.98% |
| stressed | B2 | 308 | 1464 | -15.48% | -100.6% | 15.0% | -6.70 | 0.47 | 98.7 | 3113.99 / 3113.99 | -17.75% | -2.25% | -1.08% |

| scenario | paired intervals | resampling blocks | Sharpe B2−VOL | 90% interval | ann. log return B2−VOL | mean log diff | standardized | B2−FIXED |
|---|---|---|---|---|---|---|---|---|
| ordinary | 308 | 7 | -1.072 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -15.50% | -0.00008 | -0.069 | -0.00013 |
| stressed | 308 | 7 | -1.615 | unavailable: 7 complete block(s) of 42 intervals; PS1 needs 10 | -23.60% | -0.00013 | -0.105 | -0.00017 |

Dependence: adjacent, non-overlapping intervals that are serially dependent (volatility clusters); 42-interval blocks are the bootstrap's resampling unit, not a measured effective sample size. Uncertainty: moving-block bootstrap of paired intervals (B2 and VOL (log return, dt_h) pairs resampled together), blocks of 42 intervals, 5,000 resamples, seed 20261003; 90% percentile interval of the duration-weighted Sharpe difference. Baseline: VOL (primary), FIXED (control).
Open interval since 2026-12-03T00:00:00Z: pending - not marked until the next executed rebalance.
Checkpoints: C1 after 180 days with ≥10 blocks (recorded: False); C2 after 365 days with ≥20 blocks (recorded: False). Owner: operator (paper_ps1.py checkpoint C1|C2 "<note>"); the job never records one. Progress: 61.0 days, 7 complete block(s).

Simulated fills on captured quotes; not executions. Sizing only - no direction is tested. No status here is a trading edge or an entry endorsement.
