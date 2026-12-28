# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-28T04:31:34.755Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-28T00:30:00.000Z; last scored 2026-12-28T00:39:10.011Z. Stream start: 2026-10-01T00:00:00Z. Registered 702, confirmed 702, eligible 702. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 485 | 232 | 204 | 57 | 253 | 0 | 0 | 0 | -0.00548 | -0.00329 | 125/0/107 | 0.0125 | -0.133 | unavailable (5) | -0.07529 | -0.06981 |
| 24h | 480 | 227 | 51 | 220 | 253 | 0 | 0 | 0 | -0.00999 | -0.00473 | 122/0/105 | 0.03 | -0.1785 | unavailable (5) | -0.10874 | -0.09875 |
| 72h | 468 | 215 | 21 | 215 | 253 | 0 | 0 | 0 | -0.01393 | -0.01732 | 138/0/77 | 0.0565 | -0.2396 | unavailable (5) | -0.07054 | -0.05661 |

Overlap (from actual windows): 4h: 57 of 232 windows overlap another; the largest disjoint subset has 204; 24h: 220 of 227 windows overlap another; the largest disjoint subset has 51; 72h: 215 of 215 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
