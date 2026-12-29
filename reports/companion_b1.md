# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T16:32:30.535Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T12:25:00.000Z; last scored 2026-12-29T12:59:43.558Z. Stream start: 2026-10-01T00:00:00Z. Registered 729, confirmed 729, eligible 729. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 494 | 241 | 211 | 61 | 253 | 0 | 0 | 0 | -0.00568 | -0.00352 | 130/0/111 | 0.0132 | -0.1371 | unavailable (5) | -0.07256 | -0.06688 |
| 24h | 489 | 236 | 53 | 229 | 253 | 0 | 0 | 0 | -0.00896 | -0.00435 | 126/0/110 | 0.0268 | -0.1574 | unavailable (5) | -0.10013 | -0.09117 |
| 72h | 477 | 224 | 22 | 224 | 253 | 0 | 0 | 0 | -0.01846 | -0.02108 | 147/0/77 | 0.0743 | -0.3019 | unavailable (5) | -0.08444 | -0.06599 |

Overlap (from actual windows): 4h: 61 of 241 windows overlap another; the largest disjoint subset has 211; 24h: 229 of 236 windows overlap another; the largest disjoint subset has 53; 72h: 224 of 224 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
