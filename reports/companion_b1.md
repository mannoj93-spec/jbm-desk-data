# RC1D companion benchmark: B2 vs B1 (HAR/calendar without DVOL)

Generated 2026-12-24T00:33:37.843Z by companion-1.3.0; observation cutoff (latest included outcome-window end) 2026-12-23T20:25:00.000Z; last scored 2026-12-23T20:48:27.609Z. Stream start: 2026-10-01T00:00:00Z. Registered 627, confirmed 627, eligible 627. Lifecycle active. Evidence class: **descriptive**. Integrity: ok (0 recorded failure rows).

> Descriptive forecast-accuracy evidence only. It says whether DVOL adds to B1's range forecast; it says nothing about direction, sizing or trading returns. Late or missing companions stay late or missing.

| horizon | RC1D scored | paired | largest disjoint subset | overlapping | missing | late | unscored | excluded (integrity) | B2−B1 mean | median | B2 better/tie/worse | rel. MAE reduction | standardized | 95% (resampling blocks) | B2−B0 mean | B1−B0 mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 460 | 207 | 185 | 44 | 253 | 0 | 0 | 0 | -0.00657 | -0.00533 | 113/0/94 | 0.0149 | -0.1772 | unavailable (4) | -0.08045 | -0.07388 |
| 24h | 455 | 202 | 47 | 195 | 253 | 0 | 0 | 0 | -0.00614 | -0.0032 | 104/0/98 | 0.0179 | -0.1237 | unavailable (4) | -0.10614 | -0.1 |
| 72h | 443 | 197 | 20 | 197 | 246 | 0 | 0 | 0 | -0.01522 | -0.01937 | 129/0/68 | 0.0607 | -0.2972 | unavailable (4) | -0.05857 | -0.04335 |

Overlap (from actual windows): 4h: 44 of 207 windows overlap another; the largest disjoint subset has 185; 24h: 195 of 202 windows overlap another; the largest disjoint subset has 47; 72h: 197 of 197 windows overlap another; the largest disjoint subset has 20.

Not registered, by reason: late (702); rc1d-unavailable (168)

Method: companion-eval-1 (2026-09-30): rc1d-eval-1 applied to B2 vs B1 on eligible paired windows. Uncertainty: moving-block bootstrap of paired differences, blocks of 42 decisions (a resampling device for dependence, not a measured effective sample size), 2000 resamples, seed 20260930, 95% interval; reported only from 10 blocks. Descriptive. B2 vs B0 here is restricted to windows with an eligible companion, so it can differ from reports/range_status.json (all eligible RC1D windows). Overlapping windows are dependent.
Evidence class rule: no pre-registered success threshold exists for the companion, so its ceiling is 'exploratory' (an interval with no decision rule); 'descriptive' below the block minimum; 'unavailable' with no scored pair or any integrity failure; 'retired' once terminated.
