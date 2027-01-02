# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2027-01-02T08:32:31.852Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2027-01-02T04:30:00.000Z; last scored 2027-01-02T05:37:31.806Z. Stream start: 2026-10-01T00:00:00Z. Registered 795, confirmed 795, eligible 795. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 516 | 263 | 227 | 74 | 253 | 0 | 0 | 0 | -0.00546 | -0.00352 | 141/0/122 | 0.0125 | -0.1271 | unavailable (6) | -0.06248 | -0.05702 |
| 24h | 511 | 258 | 56 | 251 | 253 | 0 | 0 | 0 | -0.00794 | -0.00379 | 136/0/122 | 0.0233 | -0.1358 | unavailable (6) | -0.0954 | -0.08746 |
| 72h | 499 | 246 | 23 | 246 | 253 | 0 | 0 | 0 | -0.023 | -0.02622 | 167/0/79 | 0.0932 | -0.3673 | unavailable (5) | -0.08264 | -0.05964 |

Overlap (from actual windows): 4h: 74 of 263 windows overlap another; the largest disjoint subset has 227; 24h: 251 of 258 windows overlap another; the largest disjoint subset has 56; 72h: 246 of 246 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
