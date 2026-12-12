# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-12T20:23:00.740Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-12T12:30:00.000Z; last scored 2026-12-12T13:17:00.144Z. Stream start: 2026-10-01T00:00:00Z. Registered 576, confirmed 576, eligible 576. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 393 | 191 | 171 | 40 | 202 | 0 | 0 | 0 | -0.00586 | -0.00297 | 102/0/89 | 0.0136 | -0.1662 | unavailable (4) | -0.09009 | -0.08423 |
| 24h | 388 | 191 | 41 | 188 | 197 | 0 | 0 | 0 | -0.00833 | -0.00335 | 101/0/90 | 0.0244 | -0.1749 | unavailable (4) | -0.10681 | -0.09847 |
| 72h | 376 | 190 | 17 | 189 | 186 | 0 | 0 | 0 | -0.01602 | -0.01957 | 126/0/64 | 0.0631 | -0.329 | unavailable (4) | -0.05886 | -0.04283 |

Overlap (from actual windows): 4h: 40 of 191 windows overlap another; the largest disjoint subset has 171; 24h: 188 of 191 windows overlap another; the largest disjoint subset has 41; 72h: 189 of 190 windows overlap another; the largest disjoint subset has 17.

Not registered, by reason: late (561); rc1d-unavailable (159)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
