# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-28T19:38:53.511Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-28T16:25:00.000Z; last scored 2026-12-28T17:32:56.545Z. Stream start: 2026-10-01T00:00:00Z. Registered 711, confirmed 711, eligible 711. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 489 | 236 | 207 | 59 | 253 | 0 | 0 | 0 | -0.00515 | -0.00301 | 126/0/110 | 0.0119 | -0.1249 | unavailable (5) | -0.07388 | -0.06873 |
| 24h | 484 | 231 | 52 | 224 | 253 | 0 | 0 | 0 | -0.00836 | -0.00362 | 122/0/109 | 0.0252 | -0.1471 | unavailable (5) | -0.10409 | -0.09573 |
| 72h | 472 | 219 | 22 | 219 | 253 | 0 | 0 | 0 | -0.01602 | -0.01977 | 142/0/77 | 0.0647 | -0.2687 | unavailable (5) | -0.07742 | -0.06139 |

Overlap (from actual windows): 4h: 59 of 236 windows overlap another; the largest disjoint subset has 207; 24h: 224 of 231 windows overlap another; the largest disjoint subset has 52; 72h: 219 of 219 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
