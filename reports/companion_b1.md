# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-25T15:47:10.465Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-25T12:30:00.000Z; last scored 2026-12-25T13:17:56.467Z. Stream start: 2026-10-01T00:00:00Z. Registered 654, confirmed 654, eligible 654. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 470 | 217 | 193 | 48 | 253 | 0 | 0 | 0 | -0.00644 | -0.00533 | 118/0/99 | 0.0146 | -0.1696 | unavailable (5) | -0.076 | -0.06956 |
| 24h | 465 | 212 | 49 | 205 | 253 | 0 | 0 | 0 | -0.00582 | -0.0032 | 109/0/103 | 0.0171 | -0.1147 | unavailable (5) | -0.09901 | -0.09319 |
| 72h | 453 | 200 | 21 | 200 | 253 | 0 | 0 | 0 | -0.01323 | -0.01708 | 129/0/71 | 0.0532 | -0.2482 | unavailable (4) | -0.0545 | -0.04127 |

Overlap (from actual windows): 4h: 48 of 217 windows overlap another; the largest disjoint subset has 193; 24h: 205 of 212 windows overlap another; the largest disjoint subset has 49; 72h: 200 of 200 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
