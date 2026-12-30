# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T12:32:07.110Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T08:30:00.000Z; last scored 2026-12-30T08:39:27.123Z. Stream start: 2026-10-01T00:00:00Z. Registered 744, confirmed 744, eligible 744. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 499 | 246 | 214 | 65 | 253 | 0 | 0 | 0 | -0.00549 | -0.00329 | 132/0/114 | 0.0128 | -0.132 | unavailable (5) | -0.07055 | -0.06506 |
| 24h | 494 | 241 | 53 | 234 | 253 | 0 | 0 | 0 | -0.0103 | -0.00501 | 131/0/110 | 0.0306 | -0.1805 | unavailable (5) | -0.0979 | -0.0876 |
| 72h | 482 | 229 | 22 | 229 | 253 | 0 | 0 | 0 | -0.02044 | -0.02225 | 152/0/77 | 0.0815 | -0.3301 | unavailable (5) | -0.08758 | -0.06714 |

Overlap (from actual windows): 4h: 65 of 246 windows overlap another; the largest disjoint subset has 214; 24h: 234 of 241 windows overlap another; the largest disjoint subset has 53; 72h: 229 of 229 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
