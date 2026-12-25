# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-25T20:32:12.308Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-25T16:30:00.000Z; last scored 2026-12-25T16:38:01.764Z. Stream start: 2026-10-01T00:00:00Z. Registered 660, confirmed 660, eligible 660. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 471 | 218 | 193 | 50 | 253 | 0 | 0 | 0 | -0.00608 | -0.00442 | 118/0/100 | 0.0138 | -0.1587 | unavailable (5) | -0.07606 | -0.06998 |
| 24h | 466 | 213 | 49 | 206 | 253 | 0 | 0 | 0 | -0.00618 | -0.00321 | 110/0/103 | 0.0182 | -0.1215 | unavailable (5) | -0.09866 | -0.09247 |
| 72h | 454 | 201 | 21 | 201 | 253 | 0 | 0 | 0 | -0.0126 | -0.01685 | 129/0/72 | 0.0506 | -0.2336 | unavailable (4) | -0.05281 | -0.04021 |

Overlap (from actual windows): 4h: 50 of 218 windows overlap another; the largest disjoint subset has 193; 24h: 206 of 213 windows overlap another; the largest disjoint subset has 49; 72h: 201 of 201 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
