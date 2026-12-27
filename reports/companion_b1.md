# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-27T00:13:33.555Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-26T20:25:00.000Z; last scored 2026-12-26T20:49:49.735Z. Stream start: 2026-10-01T00:00:00Z. Registered 678, confirmed 678, eligible 678. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 478 | 225 | 199 | 52 | 253 | 0 | 0 | 0 | -0.0059 | -0.00533 | 122/0/103 | 0.0133 | -0.145 | unavailable (5) | -0.07409 | -0.06819 |
| 24h | 473 | 220 | 50 | 213 | 253 | 0 | 0 | 0 | -0.00763 | -0.00349 | 116/0/104 | 0.0227 | -0.1456 | unavailable (5) | -0.10005 | -0.09242 |
| 72h | 461 | 208 | 21 | 208 | 253 | 0 | 0 | 0 | -0.01267 | -0.01682 | 133/0/75 | 0.052 | -0.2254 | unavailable (4) | -0.05711 | -0.04444 |

Overlap (from actual windows): 4h: 52 of 225 windows overlap another; the largest disjoint subset has 199; 24h: 213 of 220 windows overlap another; the largest disjoint subset has 50; 72h: 208 of 208 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
