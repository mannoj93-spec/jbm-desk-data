# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T22:37:45.900Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T20:40:00.000Z; last scored 2026-12-29T21:37:51.589Z. Stream start: 2026-10-01T00:00:00Z. Registered 732, confirmed 732, eligible 732. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 496 | 243 | 212 | 63 | 253 | 0 | 0 | 0 | -0.00571 | -0.00352 | 131/0/112 | 0.0133 | -0.1377 | unavailable (5) | -0.07213 | -0.06642 |
| 24h | 491 | 238 | 53 | 231 | 253 | 0 | 0 | 0 | -0.00944 | -0.00483 | 128/0/110 | 0.0282 | -0.1659 | unavailable (5) | -0.09945 | -0.09001 |
| 72h | 479 | 226 | 22 | 226 | 253 | 0 | 0 | 0 | -0.01932 | -0.0216 | 149/0/77 | 0.0775 | -0.3139 | unavailable (5) | -0.08577 | -0.06645 |

Overlap (from actual windows): 4h: 63 of 243 windows overlap another; the largest disjoint subset has 212; 24h: 231 of 238 windows overlap another; the largest disjoint subset has 53; 72h: 226 of 226 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
