# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-28T16:33:01.844Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-28T12:30:00.000Z; last scored 2026-12-28T13:48:02.931Z. Stream start: 2026-10-01T00:00:00Z. Registered 711, confirmed 711, eligible 711. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 488 | 235 | 207 | 57 | 253 | 0 | 0 | 0 | -0.00534 | -0.00306 | 126/0/109 | 0.0122 | -0.1296 | unavailable (5) | -0.07447 | -0.06913 |
| 24h | 483 | 230 | 52 | 223 | 253 | 0 | 0 | 0 | -0.00874 | -0.00379 | 122/0/108 | 0.0263 | -0.1543 | unavailable (5) | -0.10501 | -0.09627 |
| 72h | 471 | 218 | 22 | 218 | 253 | 0 | 0 | 0 | -0.01546 | -0.01957 | 141/0/77 | 0.0625 | -0.2613 | unavailable (5) | -0.07574 | -0.06027 |

Overlap (from actual windows): 4h: 57 of 235 windows overlap another; the largest disjoint subset has 207; 24h: 223 of 230 windows overlap another; the largest disjoint subset has 52; 72h: 218 of 218 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
