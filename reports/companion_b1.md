# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T20:30:36.015Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-27T16:30:00.000Z; last scored 2026-12-27T16:39:14.905Z. Stream start: 2026-10-01T00:00:00Z. Registered 696, confirmed 696, eligible 696. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 483 | 230 | 203 | 55 | 253 | 0 | 0 | 0 | -0.00552 | -0.00329 | 124/0/106 | 0.0126 | -0.1347 | unavailable (5) | -0.07615 | -0.07062 |
| 24h | 478 | 225 | 51 | 218 | 253 | 0 | 0 | 0 | -0.00906 | -0.00397 | 120/0/105 | 0.0272 | -0.1637 | unavailable (5) | -0.10714 | -0.09808 |
| 72h | 466 | 213 | 21 | 213 | 253 | 0 | 0 | 0 | -0.01298 | -0.01685 | 136/0/77 | 0.0534 | -0.2256 | unavailable (5) | -0.06677 | -0.05379 |

Overlap (from actual windows): 4h: 55 of 230 windows overlap another; the largest disjoint subset has 203; 24h: 218 of 225 windows overlap another; the largest disjoint subset has 51; 72h: 213 of 213 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
