# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T15:14:21.638Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-27T12:30:00.000Z; last scored 2026-12-27T13:03:11.537Z. Stream start: 2026-10-01T00:00:00Z. Registered 690, confirmed 690, eligible 690. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 482 | 229 | 202 | 55 | 253 | 0 | 0 | 0 | -0.0058 | -0.00352 | 124/0/105 | 0.0132 | -0.1419 | unavailable (5) | -0.07789 | -0.07209 |
| 24h | 477 | 224 | 51 | 217 | 253 | 0 | 0 | 0 | -0.00857 | -0.00379 | 119/0/105 | 0.0257 | -0.1559 | unavailable (5) | -0.10544 | -0.09687 |
| 72h | 465 | 212 | 21 | 212 | 253 | 0 | 0 | 0 | -0.0125 | -0.01682 | 135/0/77 | 0.0516 | -0.2183 | unavailable (5) | -0.06463 | -0.05212 |

Overlap (from actual windows): 4h: 55 of 229 windows overlap another; the largest disjoint subset has 202; 24h: 217 of 224 windows overlap another; the largest disjoint subset has 51; 72h: 212 of 212 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
