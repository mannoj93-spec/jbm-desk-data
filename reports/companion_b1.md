# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-26T08:32:00.019Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T04:30:00.000Z; last scored 2026-12-26T05:32:42.141Z. Stream start: 2026-10-01T00:00:00Z. Registered 669, confirmed 669, eligible 669. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 474 | 221 | 196 | 50 | 253 | 0 | 0 | 0 | -0.0055 | -0.00352 | 119/0/102 | 0.0124 | -0.1396 | unavailable (5) | -0.07147 | -0.06597 |
| 24h | 469 | 216 | 49 | 209 | 253 | 0 | 0 | 0 | -0.00722 | -0.00329 | 113/0/103 | 0.0213 | -0.1408 | unavailable (5) | -0.0974 | -0.09018 |
| 72h | 457 | 204 | 21 | 204 | 253 | 0 | 0 | 0 | -0.01312 | -0.01708 | 131/0/73 | 0.0531 | -0.2364 | unavailable (4) | -0.05349 | -0.04037 |

Overlap (from actual windows): 4h: 50 of 221 windows overlap another; the largest disjoint subset has 196; 24h: 209 of 216 windows overlap another; the largest disjoint subset has 49; 72h: 204 of 204 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
