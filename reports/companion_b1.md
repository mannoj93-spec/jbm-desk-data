# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T04:32:30.693Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T00:30:00.000Z; last scored 2026-12-30T01:33:09.086Z. Stream start: 2026-10-01T00:00:00Z. Registered 738, confirmed 738, eligible 738. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 497 | 244 | 212 | 65 | 253 | 0 | 0 | 0 | -0.0059 | -0.00442 | 132/0/112 | 0.0137 | -0.1421 | unavailable (5) | -0.07219 | -0.06629 |
| 24h | 492 | 239 | 53 | 232 | 253 | 0 | 0 | 0 | -0.00972 | -0.00493 | 129/0/110 | 0.029 | -0.1708 | unavailable (5) | -0.09896 | -0.08924 |
| 72h | 480 | 227 | 22 | 227 | 253 | 0 | 0 | 0 | -0.01975 | -0.0221 | 150/0/77 | 0.079 | -0.3198 | unavailable (5) | -0.08631 | -0.06656 |

Overlap (from actual windows): 4h: 65 of 244 windows overlap another; the largest disjoint subset has 212; 24h: 232 of 239 windows overlap another; the largest disjoint subset has 53; 72h: 227 of 227 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
