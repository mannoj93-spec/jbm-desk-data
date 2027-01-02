# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2027-01-02T16:55:06.245Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2027-01-02T12:30:00.000Z; last scored 2027-01-02T12:47:42.714Z. Stream start: 2026-10-01T00:00:00Z. Registered 801, confirmed 801, eligible 801. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 518 | 265 | 228 | 76 | 253 | 0 | 0 | 0 | -0.00572 | -0.00352 | 143/0/122 | 0.0132 | -0.133 | unavailable (6) | -0.06385 | -0.05812 |
| 24h | 513 | 260 | 56 | 253 | 253 | 0 | 0 | 0 | -0.0072 | -0.00349 | 136/0/124 | 0.0209 | -0.1223 | unavailable (6) | -0.0921 | -0.0849 |
| 72h | 501 | 248 | 23 | 248 | 253 | 0 | 0 | 0 | -0.02198 | -0.02521 | 167/0/81 | 0.0887 | -0.3467 | unavailable (5) | -0.08032 | -0.05834 |

Overlap (from actual windows): 4h: 76 of 265 windows overlap another; the largest disjoint subset has 228; 24h: 253 of 260 windows overlap another; the largest disjoint subset has 56; 72h: 248 of 248 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
