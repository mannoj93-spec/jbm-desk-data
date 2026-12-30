# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-30T20:32:10.033Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-30T16:30:00.000Z; last scored 2026-12-30T17:05:36.065Z. Stream start: 2026-10-01T00:00:00Z. Registered 750, confirmed 750, eligible 750. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 501 | 248 | 215 | 67 | 253 | 0 | 0 | 0 | -0.00547 | -0.00329 | 133/0/115 | 0.0128 | -0.1312 | unavailable (5) | -0.06945 | -0.06399 |
| 24h | 496 | 243 | 54 | 236 | 253 | 0 | 0 | 0 | -0.01083 | -0.00551 | 133/0/110 | 0.032 | -0.1896 | unavailable (5) | -0.09741 | -0.08658 |
| 72h | 484 | 231 | 22 | 231 | 253 | 0 | 0 | 0 | -0.02111 | -0.02298 | 154/0/77 | 0.0837 | -0.34 | unavailable (5) | -0.08806 | -0.06695 |

Overlap (from actual windows): 4h: 67 of 248 windows overlap another; the largest disjoint subset has 215; 24h: 236 of 243 windows overlap another; the largest disjoint subset has 54; 72h: 231 of 231 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
