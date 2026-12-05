# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-05T16:27:16.561Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-05T12:30:00.000Z; last scored 2026-12-05T13:48:17.912Z. Stream start: 2026-10-01T00:00:00Z. Registered 567, confirmed 567, eligible 567. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 350 | 188 | 168 | 40 | 162 | 0 | 0 | 0 | -0.00598 | -0.00301 | 100/0/88 | 0.014 | -0.1695 | unavailable (4) | -0.08984 | -0.08386 |
| 24h | 345 | 186 | 38 | 185 | 159 | 0 | 0 | 0 | -0.00833 | -0.00349 | 98/0/88 | 0.0246 | -0.176 | unavailable (4) | -0.10856 | -0.10023 |
| 72h | 333 | 186 | 15 | 186 | 147 | 0 | 0 | 0 | -0.01444 | -0.01708 | 122/0/64 | 0.0575 | -0.3065 | unavailable (4) | -0.05726 | -0.04282 |

Overlap (from actual windows): 4h: 40 of 188 windows overlap another; the largest disjoint subset has 168; 24h: 185 of 186 windows overlap another; the largest disjoint subset has 38; 72h: 186 of 186 windows overlap another; the largest disjoint subset has 15.

Not registered, by reason: late (444); rc1d-unavailable (156)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
