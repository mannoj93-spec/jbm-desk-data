# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-26T16:30:17.256Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T12:30:00.000Z; last scored 2026-12-26T13:03:00.781Z. Stream start: 2026-10-01T00:00:00Z. Registered 675, confirmed 675, eligible 675. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 476 | 223 | 198 | 50 | 253 | 0 | 0 | 0 | -0.00544 | -0.00352 | 120/0/103 | 0.0123 | -0.1349 | unavailable (5) | -0.07028 | -0.06484 |
| 24h | 471 | 218 | 50 | 211 | 253 | 0 | 0 | 0 | -0.00807 | -0.00349 | 115/0/103 | 0.0239 | -0.1557 | unavailable (5) | -0.09903 | -0.09097 |
| 72h | 459 | 206 | 21 | 206 | 253 | 0 | 0 | 0 | -0.0122 | -0.01682 | 131/0/75 | 0.0498 | -0.2179 | unavailable (4) | -0.05442 | -0.04222 |

Overlap (from actual windows): 4h: 50 of 223 windows overlap another; the largest disjoint subset has 198; 24h: 211 of 218 windows overlap another; the largest disjoint subset has 50; 72h: 206 of 206 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
