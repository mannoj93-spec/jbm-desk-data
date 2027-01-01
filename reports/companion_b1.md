# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2027-01-01T07:51:59.497Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2027-01-01T04:30:00.000Z; last scored 2027-01-01T04:37:15.099Z. Stream start: 2026-10-01T00:00:00Z. Registered 774, confirmed 774, eligible 774. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 510 | 257 | 222 | 72 | 253 | 0 | 0 | 0 | -0.00573 | -0.00352 | 138/0/119 | 0.0133 | -0.1348 | unavailable (6) | -0.06514 | -0.05941 |
| 24h | 505 | 252 | 55 | 245 | 253 | 0 | 0 | 0 | -0.00869 | -0.00435 | 134/0/118 | 0.0256 | -0.1505 | unavailable (6) | -0.09817 | -0.08948 |
| 72h | 493 | 240 | 23 | 240 | 253 | 0 | 0 | 0 | -0.02371 | -0.02521 | 163/0/77 | 0.0951 | -0.3795 | unavailable (5) | -0.08605 | -0.06235 |

Overlap (from actual windows): 4h: 72 of 257 windows overlap another; the largest disjoint subset has 222; 24h: 245 of 252 windows overlap another; the largest disjoint subset has 55; 72h: 240 of 240 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
