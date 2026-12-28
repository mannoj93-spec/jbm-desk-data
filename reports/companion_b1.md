# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-28T12:26:41.132Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-28T08:30:00.000Z; last scored 2026-12-28T08:39:02.196Z. Stream start: 2026-10-01T00:00:00Z. Registered 708, confirmed 708, eligible 708. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 487 | 234 | 206 | 57 | 253 | 0 | 0 | 0 | -0.00517 | -0.00301 | 125/0/109 | 0.0119 | -0.1255 | unavailable (5) | -0.07501 | -0.06984 |
| 24h | 482 | 229 | 52 | 222 | 253 | 0 | 0 | 0 | -0.00912 | -0.00397 | 122/0/107 | 0.0275 | -0.1614 | unavailable (5) | -0.10616 | -0.09704 |
| 72h | 470 | 217 | 22 | 217 | 253 | 0 | 0 | 0 | -0.01489 | -0.01937 | 140/0/77 | 0.0602 | -0.2536 | unavailable (5) | -0.07404 | -0.05915 |

Overlap (from actual windows): 4h: 57 of 234 windows overlap another; the largest disjoint subset has 206; 24h: 222 of 229 windows overlap another; the largest disjoint subset has 52; 72h: 217 of 217 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
