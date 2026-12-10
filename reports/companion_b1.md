# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-10T09:06:54.291Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-09T20:30:00.000Z; last scored 2026-12-09T21:17:32.163Z. Stream start: 2026-10-01T00:00:00Z. Registered 570, confirmed 570, eligible 570. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 379 | 190 | 170 | 40 | 189 | 0 | 0 | 0 | -0.00613 | -0.00301 | 102/0/88 | 0.0142 | -0.1743 | unavailable (4) | -0.09161 | -0.08549 |
| 24h | 374 | 190 | 40 | 188 | 184 | 0 | 0 | 0 | -0.00845 | -0.00349 | 101/0/89 | 0.0247 | -0.1771 | unavailable (4) | -0.10477 | -0.09632 |
| 72h | 362 | 189 | 16 | 189 | 173 | 0 | 0 | 0 | -0.01543 | -0.01937 | 125/0/64 | 0.0607 | -0.3206 | unavailable (4) | -0.05935 | -0.04392 |

Overlap (from actual windows): 4h: 40 of 190 windows overlap another; the largest disjoint subset has 170; 24h: 188 of 190 windows overlap another; the largest disjoint subset has 40; 72h: 189 of 189 windows overlap another; the largest disjoint subset has 16.

Not registered, by reason: late (522); rc1d-unavailable (159)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
