# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-31T16:54:12.396Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-31T12:30:00.000Z; last scored 2026-12-31T12:37:52.409Z. Stream start: 2026-10-01T00:00:00Z. Registered 765, confirmed 765, eligible 765. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 506 | 253 | 219 | 69 | 253 | 0 | 0 | 0 | -0.00535 | -0.00306 | 135/0/118 | 0.0125 | -0.1271 | unavailable (6) | -0.06783 | -0.06248 |
| 24h | 501 | 248 | 55 | 241 | 253 | 0 | 0 | 0 | -0.00986 | -0.00497 | 134/0/114 | 0.029 | -0.1716 | unavailable (5) | -0.09771 | -0.08785 |
| 72h | 489 | 236 | 23 | 236 | 253 | 0 | 0 | 0 | -0.02279 | -0.02388 | 159/0/77 | 0.0906 | -0.3648 | unavailable (5) | -0.08703 | -0.06424 |

Overlap (from actual windows): 4h: 69 of 253 windows overlap another; the largest disjoint subset has 219; 24h: 241 of 248 windows overlap another; the largest disjoint subset has 55; 72h: 236 of 236 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
