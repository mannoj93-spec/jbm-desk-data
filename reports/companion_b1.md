# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T08:30:58.054Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-27T04:30:00.000Z; last scored 2026-12-27T05:22:16.550Z. Stream start: 2026-10-01T00:00:00Z. Registered 687, confirmed 687, eligible 687. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 480 | 227 | 200 | 54 | 253 | 0 | 0 | 0 | -0.00618 | -0.00533 | 124/0/103 | 0.014 | -0.1517 | unavailable (5) | -0.07671 | -0.07053 |
| 24h | 475 | 222 | 50 | 215 | 253 | 0 | 0 | 0 | -0.00748 | -0.00349 | 117/0/105 | 0.0223 | -0.1385 | unavailable (5) | -0.10215 | -0.09467 |
| 72h | 463 | 210 | 21 | 210 | 253 | 0 | 0 | 0 | -0.01166 | -0.01608 | 133/0/77 | 0.0482 | -0.2049 | unavailable (5) | -0.05969 | -0.04803 |

Overlap (from actual windows): 4h: 54 of 227 windows overlap another; the largest disjoint subset has 200; 24h: 215 of 222 windows overlap another; the largest disjoint subset has 50; 72h: 210 of 210 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
