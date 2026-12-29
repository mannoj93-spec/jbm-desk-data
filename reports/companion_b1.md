# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-29T08:32:42.104Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-29T04:30:00.000Z; last scored 2026-12-29T04:58:17.214Z. Stream start: 2026-10-01T00:00:00Z. Registered 723, confirmed 723, eligible 723. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 492 | 239 | 210 | 59 | 253 | 0 | 0 | 0 | -0.00574 | -0.00352 | 129/0/110 | 0.0133 | -0.1389 | unavailable (5) | -0.07349 | -0.06775 |
| 24h | 487 | 234 | 52 | 227 | 253 | 0 | 0 | 0 | -0.00855 | -0.00379 | 124/0/110 | 0.0258 | -0.1502 | unavailable (5) | -0.10141 | -0.09286 |
| 72h | 475 | 222 | 22 | 222 | 253 | 0 | 0 | 0 | -0.01752 | -0.0209 | 145/0/77 | 0.0707 | -0.2891 | unavailable (5) | -0.08206 | -0.06454 |

Overlap (from actual windows): 4h: 59 of 239 windows overlap another; the largest disjoint subset has 210; 24h: 227 of 234 windows overlap another; the largest disjoint subset has 52; 72h: 222 of 222 windows overlap another; the largest disjoint subset has 22.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
