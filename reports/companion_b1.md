# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-16T03:40:40.714Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-15T20:25:00.000Z; last scored 2026-12-15T21:02:32.062Z. Stream start: 2026-10-01T00:00:00Z. Registered 585, confirmed 585, eligible 585. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 413 | 194 | 174 | 40 | 219 | 0 | 0 | 0 | -0.00586 | -0.00301 | 104/0/90 | 0.0136 | -0.1646 | unavailable (4) | -0.09058 | -0.08472 |
| 24h | 408 | 194 | 43 | 190 | 214 | 0 | 0 | 0 | -0.00891 | -0.00349 | 103/0/91 | 0.026 | -0.1855 | unavailable (4) | -0.10852 | -0.0996 |
| 72h | 396 | 192 | 18 | 192 | 204 | 0 | 0 | 0 | -0.01603 | -0.01957 | 127/0/65 | 0.0631 | -0.3228 | unavailable (4) | -0.05911 | -0.04308 |

Overlap (from actual windows): 4h: 40 of 194 windows overlap another; the largest disjoint subset has 174; 24h: 190 of 194 windows overlap another; the largest disjoint subset has 43; 72h: 192 of 192 windows overlap another; the largest disjoint subset has 18.

Not registered, by reason: late (606); rc1d-unavailable (162)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
