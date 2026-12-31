# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-31T04:33:19.256Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-31T00:30:00.000Z; last scored 2026-12-31T01:18:28.433Z. Stream start: 2026-10-01T00:00:00Z. Registered 756, confirmed 756, eligible 756. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 503 | 250 | 216 | 69 | 253 | 0 | 0 | 0 | -0.00505 | -0.00301 | 133/0/117 | 0.0118 | -0.121 | unavailable (5) | -0.06853 | -0.06348 |
| 24h | 498 | 245 | 54 | 238 | 253 | 0 | 0 | 0 | -0.0108 | -0.00551 | 134/0/111 | 0.0319 | -0.1889 | unavailable (5) | -0.09721 | -0.08641 |
| 72h | 486 | 233 | 22 | 233 | 253 | 0 | 0 | 0 | -0.02182 | -0.02336 | 156/0/77 | 0.0862 | -0.3504 | unavailable (5) | -0.08794 | -0.06611 |

Overlap (from actual windows): 4h: 69 of 250 windows overlap another; the largest disjoint subset has 216; 24h: 238 of 245 windows overlap another; the largest disjoint subset has 54; 72h: 233 of 233 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
