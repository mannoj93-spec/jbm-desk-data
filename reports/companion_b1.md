# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T04:57:02.435Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-27T00:40:00.000Z; last scored 2026-12-27T01:32:54.037Z. Stream start: 2026-10-01T00:00:00Z. Registered 684, confirmed 684, eligible 684. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 479 | 226 | 200 | 52 | 253 | 0 | 0 | 0 | -0.00587 | -0.00442 | 123/0/103 | 0.0133 | -0.1447 | unavailable (5) | -0.07574 | -0.06987 |
| 24h | 474 | 221 | 50 | 214 | 253 | 0 | 0 | 0 | -0.0069 | -0.00335 | 116/0/105 | 0.0206 | -0.1292 | unavailable (5) | -0.10052 | -0.09361 |
| 72h | 462 | 209 | 21 | 209 | 253 | 0 | 0 | 0 | -0.01213 | -0.01679 | 133/0/76 | 0.05 | -0.2143 | unavailable (4) | -0.05823 | -0.0461 |

Overlap (from actual windows): 4h: 52 of 226 windows overlap another; the largest disjoint subset has 200; 24h: 214 of 221 windows overlap another; the largest disjoint subset has 50; 72h: 209 of 209 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
