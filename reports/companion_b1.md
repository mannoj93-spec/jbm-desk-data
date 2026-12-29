# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T00:34:37.339Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-28T20:30:00.000Z; last scored 2026-12-28T21:19:02.053Z. Stream start: 2026-10-01T00:00:00Z. Registered 717, confirmed 717, eligible 717. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 490 | 237 | 208 | 59 | 253 | 0 | 0 | 0 | -0.00532 | -0.00306 | 127/0/110 | 0.0122 | -0.1291 | unavailable (5) | -0.07346 | -0.06813 |
| 24h | 485 | 232 | 52 | 225 | 253 | 0 | 0 | 0 | -0.00803 | -0.00349 | 122/0/110 | 0.0243 | -0.1411 | unavailable (5) | -0.10321 | -0.09517 |
| 72h | 473 | 220 | 22 | 220 | 253 | 0 | 0 | 0 | -0.0165 | -0.02025 | 143/0/77 | 0.0667 | -0.2754 | unavailable (5) | -0.0791 | -0.0626 |

Overlap (from actual windows): 4h: 59 of 237 windows overlap another; the largest disjoint subset has 208; 24h: 225 of 232 windows overlap another; the largest disjoint subset has 52; 72h: 220 of 220 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
