# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-18T06:07:49.873Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-17T16:30:00.000Z; last scored 2026-12-17T16:57:17.962Z. Stream start: 2026-10-01T00:00:00Z. Registered 585, confirmed 585, eligible 585. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 426 | 195 | 175 | 40 | 231 | 0 | 0 | 0 | -0.00597 | -0.00306 | 105/0/90 | 0.0139 | -0.1679 | unavailable (4) | -0.08953 | -0.08356 |
| 24h | 421 | 195 | 44 | 190 | 226 | 0 | 0 | 0 | -0.00875 | -0.00335 | 103/0/92 | 0.0257 | -0.1825 | unavailable (4) | -0.10898 | -0.10023 |
| 72h | 409 | 194 | 18 | 194 | 215 | 0 | 0 | 0 | -0.01498 | -0.01834 | 127/0/67 | 0.0594 | -0.2967 | unavailable (4) | -0.05722 | -0.04225 |

Overlap (from actual windows): 4h: 40 of 195 windows overlap another; the largest disjoint subset has 175; 24h: 190 of 195 windows overlap another; the largest disjoint subset has 44; 72h: 194 of 194 windows overlap another; the largest disjoint subset has 18.

Not registered, by reason: late (645); rc1d-unavailable (162)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
