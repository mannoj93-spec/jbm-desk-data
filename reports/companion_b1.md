# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-26T05:14:49.554Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T00:25:00.000Z; last scored 2026-12-26T00:47:52.000Z. Stream start: 2026-10-01T00:00:00Z. Registered 666, confirmed 666, eligible 666. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 473 | 220 | 195 | 50 | 253 | 0 | 0 | 0 | -0.00603 | -0.00442 | 119/0/101 | 0.0136 | -0.1557 | unavailable (5) | -0.07357 | -0.06754 |
| 24h | 468 | 215 | 49 | 208 | 253 | 0 | 0 | 0 | -0.00687 | -0.00322 | 112/0/103 | 0.0202 | -0.1343 | unavailable (5) | -0.09724 | -0.09037 |
| 72h | 456 | 203 | 21 | 203 | 253 | 0 | 0 | 0 | -0.01259 | -0.01685 | 130/0/73 | 0.0508 | -0.2285 | unavailable (4) | -0.05245 | -0.03987 |

Overlap (from actual windows): 4h: 50 of 220 windows overlap another; the largest disjoint subset has 195; 24h: 208 of 215 windows overlap another; the largest disjoint subset has 49; 72h: 203 of 203 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
