# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2027-01-02T01:52:51.638Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2027-01-02T00:30:00.000Z; last scored 2027-01-02T01:32:50.806Z. Stream start: 2026-10-01T00:00:00Z. Registered 789, confirmed 789, eligible 789. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 515 | 262 | 226 | 74 | 253 | 0 | 0 | 0 | -0.0058 | -0.00442 | 141/0/121 | 0.0133 | -0.136 | unavailable (6) | -0.06317 | -0.05736 |
| 24h | 510 | 257 | 56 | 250 | 253 | 0 | 0 | 0 | -0.00824 | -0.00397 | 136/0/121 | 0.0242 | -0.1411 | unavailable (6) | -0.09628 | -0.08804 |
| 72h | 498 | 245 | 23 | 245 | 253 | 0 | 0 | 0 | -0.02346 | -0.02628 | 167/0/78 | 0.0952 | -0.3766 | unavailable (5) | -0.08361 | -0.06015 |

Overlap (from actual windows): 4h: 74 of 262 windows overlap another; the largest disjoint subset has 226; 24h: 250 of 257 windows overlap another; the largest disjoint subset has 56; 72h: 245 of 245 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
