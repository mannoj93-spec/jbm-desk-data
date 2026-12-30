# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T16:14:29.009Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T12:30:00.000Z; last scored 2026-12-30T12:38:09.683Z. Stream start: 2026-10-01T00:00:00Z. Registered 744, confirmed 744, eligible 744. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 500 | 247 | 214 | 67 | 253 | 0 | 0 | 0 | -0.00569 | -0.00352 | 133/0/114 | 0.0133 | -0.1367 | unavailable (5) | -0.06999 | -0.0643 |
| 24h | 495 | 242 | 54 | 235 | 253 | 0 | 0 | 0 | -0.01056 | -0.00526 | 132/0/110 | 0.0312 | -0.185 | unavailable (5) | -0.09755 | -0.08699 |
| 72h | 483 | 230 | 22 | 230 | 253 | 0 | 0 | 0 | -0.02075 | -0.02261 | 153/0/77 | 0.0825 | -0.3349 | unavailable (5) | -0.08788 | -0.06713 |

Overlap (from actual windows): 4h: 67 of 247 windows overlap another; the largest disjoint subset has 214; 24h: 235 of 242 windows overlap another; the largest disjoint subset has 54; 72h: 230 of 230 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
