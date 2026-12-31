# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-31T20:32:44.847Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-31T16:30:00.000Z; last scored 2026-12-31T17:03:08.369Z. Stream start: 2026-10-01T00:00:00Z. Registered 768, confirmed 768, eligible 768. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 507 | 254 | 219 | 71 | 253 | 0 | 0 | 0 | -0.00505 | -0.00301 | 135/0/119 | 0.0118 | -0.1195 | unavailable (6) | -0.0676 | -0.06255 |
| 24h | 502 | 249 | 55 | 242 | 253 | 0 | 0 | 0 | -0.00955 | -0.00493 | 134/0/115 | 0.028 | -0.1659 | unavailable (5) | -0.09741 | -0.08786 |
| 72h | 490 | 237 | 23 | 237 | 253 | 0 | 0 | 0 | -0.02313 | -0.02396 | 160/0/77 | 0.0921 | -0.3697 | unavailable (5) | -0.08684 | -0.06371 |

Overlap (from actual windows): 4h: 71 of 254 windows overlap another; the largest disjoint subset has 219; 24h: 242 of 249 windows overlap another; the largest disjoint subset has 55; 72h: 237 of 237 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
