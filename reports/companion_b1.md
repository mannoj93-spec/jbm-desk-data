# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T17:19:36.529Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T16:30:00.000Z; last scored 2026-12-29T16:38:36.646Z. Stream start: 2026-10-01T00:00:00Z. Registered 729, confirmed 729, eligible 729. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 495 | 242 | 211 | 63 | 253 | 0 | 0 | 0 | -0.00551 | -0.00329 | 130/0/112 | 0.0129 | -0.133 | unavailable (5) | -0.07218 | -0.06666 |
| 24h | 490 | 237 | 53 | 230 | 253 | 0 | 0 | 0 | -0.00919 | -0.00473 | 127/0/110 | 0.0274 | -0.1615 | unavailable (5) | -0.09965 | -0.09047 |
| 72h | 478 | 225 | 22 | 225 | 253 | 0 | 0 | 0 | -0.01889 | -0.0211 | 148/0/77 | 0.0759 | -0.3079 | unavailable (5) | -0.0853 | -0.06641 |

Overlap (from actual windows): 4h: 63 of 242 windows overlap another; the largest disjoint subset has 211; 24h: 230 of 237 windows overlap another; the largest disjoint subset has 53; 72h: 225 of 225 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
