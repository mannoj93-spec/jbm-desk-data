# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T22:09:04.132Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T20:30:00.000Z; last scored 2026-12-30T20:38:50.211Z. Stream start: 2026-10-01T00:00:00Z. Registered 750, confirmed 750, eligible 750. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 502 | 249 | 216 | 67 | 253 | 0 | 0 | 0 | -0.00525 | -0.00306 | 133/0/116 | 0.0123 | -0.1258 | unavailable (5) | -0.06893 | -0.06368 |
| 24h | 497 | 244 | 54 | 237 | 253 | 0 | 0 | 0 | -0.01108 | -0.00576 | 134/0/110 | 0.0328 | -0.1939 | unavailable (5) | -0.09737 | -0.08629 |
| 72h | 485 | 232 | 22 | 232 | 253 | 0 | 0 | 0 | -0.02144 | -0.02317 | 155/0/77 | 0.0848 | -0.345 | unavailable (5) | -0.08822 | -0.06678 |

Overlap (from actual windows): 4h: 67 of 249 windows overlap another; the largest disjoint subset has 216; 24h: 237 of 244 windows overlap another; the largest disjoint subset has 54; 72h: 232 of 232 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
