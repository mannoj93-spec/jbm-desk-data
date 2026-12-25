# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-25T21:24:34.892Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-25T20:25:00.000Z; last scored 2026-12-25T20:53:34.310Z. Stream start: 2026-10-01T00:00:00Z. Registered 660, confirmed 660, eligible 660. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 472 | 219 | 194 | 50 | 253 | 0 | 0 | 0 | -0.00637 | -0.00533 | 119/0/100 | 0.0144 | -0.1657 | unavailable (5) | -0.07515 | -0.06878 |
| 24h | 467 | 214 | 49 | 207 | 253 | 0 | 0 | 0 | -0.0065 | -0.00322 | 111/0/103 | 0.0192 | -0.1275 | unavailable (5) | -0.09775 | -0.09125 |
| 72h | 455 | 202 | 21 | 202 | 253 | 0 | 0 | 0 | -0.01197 | -0.01682 | 129/0/73 | 0.0483 | -0.2196 | unavailable (4) | -0.05166 | -0.03969 |

Overlap (from actual windows): 4h: 50 of 219 windows overlap another; the largest disjoint subset has 194; 24h: 207 of 214 windows overlap another; the largest disjoint subset has 49; 72h: 202 of 202 windows overlap another; the largest disjoint subset has 21.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
