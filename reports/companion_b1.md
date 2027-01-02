# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2027-01-02T11:53:33.022Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2027-01-02T08:25:00.000Z; last scored 2027-01-02T08:38:23.695Z. Stream start: 2026-10-01T00:00:00Z. Registered 795, confirmed 795, eligible 795. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 517 | 264 | 227 | 76 | 253 | 0 | 0 | 0 | -0.00574 | -0.00442 | 142/0/122 | 0.0132 | -0.1331 | unavailable (6) | -0.06311 | -0.05737 |
| 24h | 512 | 259 | 56 | 252 | 253 | 0 | 0 | 0 | -0.00759 | -0.00362 | 136/0/123 | 0.0221 | -0.1294 | unavailable (6) | -0.09405 | -0.08646 |
| 72h | 500 | 247 | 23 | 247 | 253 | 0 | 0 | 0 | -0.02245 | -0.02615 | 167/0/80 | 0.0909 | -0.3558 | unavailable (5) | -0.08159 | -0.05914 |

Overlap (from actual windows): 4h: 76 of 264 windows overlap another; the largest disjoint subset has 227; 24h: 252 of 259 windows overlap another; the largest disjoint subset has 56; 72h: 247 of 247 windows overlap another; the largest disjoint subset has 23.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
