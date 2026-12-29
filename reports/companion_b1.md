# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T12:12:49.057Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T08:30:00.000Z; last scored 2026-12-29T09:18:03.494Z. Stream start: 2026-10-01T00:00:00Z. Registered 726, confirmed 726, eligible 726. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 493 | 240 | 210 | 61 | 253 | 0 | 0 | 0 | -0.00548 | -0.00329 | 129/0/111 | 0.0127 | -0.1323 | unavailable (5) | -0.07272 | -0.06723 |
| 24h | 488 | 235 | 53 | 228 | 253 | 0 | 0 | 0 | -0.00878 | -0.00397 | 125/0/110 | 0.0264 | -0.1542 | unavailable (5) | -0.10056 | -0.09177 |
| 72h | 476 | 223 | 22 | 223 | 253 | 0 | 0 | 0 | -0.01797 | -0.02107 | 146/0/77 | 0.0724 | -0.2954 | unavailable (5) | -0.08336 | -0.06539 |

Overlap (from actual windows): 4h: 61 of 240 windows overlap another; the largest disjoint subset has 210; 24h: 228 of 235 windows overlap another; the largest disjoint subset has 53; 72h: 223 of 223 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
