# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T08:33:10.790Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T04:25:00.000Z; last scored 2026-12-30T04:47:59.708Z. Stream start: 2026-10-01T00:00:00Z. Registered 741, confirmed 741, eligible 741. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 498 | 245 | 213 | 65 | 253 | 0 | 0 | 0 | -0.00569 | -0.00352 | 132/0/113 | 0.0133 | -0.137 | unavailable (5) | -0.07121 | -0.06552 |
| 24h | 493 | 240 | 53 | 233 | 253 | 0 | 0 | 0 | -0.01001 | -0.00497 | 130/0/110 | 0.0298 | -0.1756 | unavailable (5) | -0.09839 | -0.08838 |
| 72h | 481 | 228 | 22 | 228 | 253 | 0 | 0 | 0 | -0.02009 | -0.02217 | 151/0/77 | 0.0802 | -0.3249 | unavailable (5) | -0.08697 | -0.06688 |

Overlap (from actual windows): 4h: 65 of 245 windows overlap another; the largest disjoint subset has 213; 24h: 233 of 240 windows overlap another; the largest disjoint subset has 53; 72h: 228 of 228 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
