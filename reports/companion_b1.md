# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-26T20:43:58.323Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T16:25:00.000Z; last scored 2026-12-26T17:17:49.664Z. Stream start: 2026-10-01T00:00:00Z. Registered 678, confirmed 678, eligible 678. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 477 | 224 | 198 | 52 | 253 | 0 | 0 | 0 | -0.00587 | -0.00442 | 121/0/103 | 0.0132 | -0.144 | unavailable (5) | -0.07189 | -0.06602 |
| 24h | 472 | 219 | 50 | 212 | 253 | 0 | 0 | 0 | -0.00824 | -0.00362 | 116/0/103 | 0.0245 | -0.1592 | unavailable (5) | -0.10039 | -0.09214 |
| 72h | 460 | 207 | 21 | 207 | 253 | 0 | 0 | 0 | -0.0127 | -0.01685 | 132/0/75 | 0.0519 | -0.2255 | unavailable (4) | -0.05587 | -0.04317 |

Overlap (from actual windows): 4h: 52 of 224 windows overlap another; the largest disjoint subset has 198; 24h: 212 of 219 windows overlap another; the largest disjoint subset has 50; 72h: 207 of 207 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
