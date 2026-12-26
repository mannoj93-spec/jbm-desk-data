# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-26T12:30:41.971Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T08:30:00.000Z; last scored 2026-12-26T09:05:46.421Z. Stream start: 2026-10-01T00:00:00Z. Registered 672, confirmed 672, eligible 672. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 475 | 222 | 197 | 50 | 253 | 0 | 0 | 0 | -0.00592 | -0.00442 | 120/0/102 | 0.0133 | -0.1487 | unavailable (5) | -0.07238 | -0.06646 |
| 24h | 470 | 217 | 50 | 210 | 253 | 0 | 0 | 0 | -0.00767 | -0.00335 | 114/0/103 | 0.0227 | -0.1486 | unavailable (5) | -0.09788 | -0.09022 |
| 72h | 458 | 205 | 21 | 205 | 253 | 0 | 0 | 0 | -0.01272 | -0.01685 | 131/0/74 | 0.0517 | -0.2287 | unavailable (4) | -0.05407 | -0.04135 |

Overlap (from actual windows): 4h: 50 of 222 windows overlap another; the largest disjoint subset has 197; 24h: 210 of 217 windows overlap another; the largest disjoint subset has 50; 72h: 205 of 205 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
