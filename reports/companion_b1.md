# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T12:32:17.617Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-27T08:30:00.000Z; last scored 2026-12-27T09:17:51.856Z. Stream start: 2026-10-01T00:00:00Z. Registered 690, confirmed 690, eligible 690. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 481 | 228 | 201 | 55 | 253 | 0 | 0 | 0 | -0.00611 | -0.00442 | 124/0/104 | 0.0139 | -0.1501 | unavailable (5) | -0.07809 | -0.07198 |
| 24h | 476 | 223 | 51 | 216 | 253 | 0 | 0 | 0 | -0.00802 | -0.00362 | 118/0/105 | 0.024 | -0.1472 | unavailable (5) | -0.10399 | -0.09598 |
| 72h | 464 | 211 | 21 | 211 | 253 | 0 | 0 | 0 | -0.01208 | -0.01679 | 134/0/77 | 0.0499 | -0.2117 | unavailable (5) | -0.06223 | -0.05015 |

Overlap (from actual windows): 4h: 55 of 228 windows overlap another; the largest disjoint subset has 201; 24h: 216 of 223 windows overlap another; the largest disjoint subset has 51; 72h: 211 of 211 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
