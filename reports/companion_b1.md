# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-20T14:56:23.808Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-20T08:15:00.000Z; last scored 2026-12-20T08:32:19.652Z. Stream start: 2026-10-01T00:00:00Z. Registered 591, confirmed 591, eligible 591. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 440 | 197 | 177 | 40 | 243 | 0 | 0 | 0 | -0.00569 | -0.00306 | 106/0/91 | 0.0132 | -0.1572 | unavailable (4) | -0.08768 | -0.08198 |
| 24h | 435 | 196 | 45 | 190 | 239 | 0 | 0 | 0 | -0.00807 | -0.00329 | 103/0/93 | 0.0237 | -0.1655 | unavailable (4) | -0.10786 | -0.09979 |
| 72h | 423 | 195 | 19 | 195 | 228 | 0 | 0 | 0 | -0.01526 | -0.01937 | 128/0/67 | 0.0606 | -0.3021 | unavailable (4) | -0.05767 | -0.04241 |

Overlap (from actual windows): 4h: 40 of 197 windows overlap another; the largest disjoint subset has 177; 24h: 190 of 196 windows overlap another; the largest disjoint subset has 45; 72h: 195 of 195 windows overlap another; the largest disjoint subset has 19.

Not registered, by reason: late (678); rc1d-unavailable (165)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
