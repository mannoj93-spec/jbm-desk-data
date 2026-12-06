# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-06T13:07:04.793Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-06T08:30:00.000Z; last scored 2026-12-06T08:47:02.841Z. Stream start: 2026-10-01T00:00:00Z. Registered 567, confirmed 567, eligible 567. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 355 | 189 | 169 | 40 | 166 | 0 | 0 | 0 | -0.00596 | -0.00297 | 101/0/88 | 0.0139 | -0.1694 | unavailable (4) | -0.0913 | -0.08534 |
| 24h | 350 | 188 | 39 | 187 | 162 | 0 | 0 | 0 | -0.00884 | -0.00349 | 100/0/88 | 0.0257 | -0.1853 | unavailable (4) | -0.10611 | -0.09727 |
| 72h | 338 | 186 | 15 | 186 | 152 | 0 | 0 | 0 | -0.01444 | -0.01708 | 122/0/64 | 0.0575 | -0.3065 | unavailable (4) | -0.05726 | -0.04282 |

Overlap (from actual windows): 4h: 40 of 189 windows overlap another; the largest disjoint subset has 169; 24h: 187 of 188 windows overlap another; the largest disjoint subset has 39; 72h: 186 of 186 windows overlap another; the largest disjoint subset has 15.

Not registered, by reason: late (459); rc1d-unavailable (156)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
