# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T04:35:38.260Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T00:30:00.000Z; last scored 2026-12-29T01:33:02.751Z. Stream start: 2026-10-01T00:00:00Z. Registered 720, confirmed 720, eligible 720. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 491 | 238 | 209 | 59 | 253 | 0 | 0 | 0 | -0.00553 | -0.00329 | 128/0/110 | 0.0128 | -0.134 | unavailable (5) | -0.07353 | -0.068 |
| 24h | 486 | 233 | 52 | 226 | 253 | 0 | 0 | 0 | -0.00831 | -0.00362 | 123/0/110 | 0.0251 | -0.1459 | unavailable (5) | -0.10246 | -0.09415 |
| 72h | 474 | 221 | 22 | 221 | 253 | 0 | 0 | 0 | -0.01706 | -0.02073 | 144/0/77 | 0.0689 | -0.2826 | unavailable (5) | -0.0808 | -0.06375 |

Overlap (from actual windows): 4h: 59 of 238 windows overlap another; the largest disjoint subset has 209; 24h: 226 of 233 windows overlap another; the largest disjoint subset has 52; 72h: 221 of 221 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
