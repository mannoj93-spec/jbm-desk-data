# Market studies

Generated 2026-12-30T10:34:08.615Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 400 | 237 | 237 |
| range | collecting (descriptive) | 400 | 219 | 214 |
| state | collecting (descriptive) | 1601 | 524 | 521 |
| paired | collecting (descriptive) | 6403 | 4290 | 4285 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.245123 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00496032 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00118295 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00239207 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.58% | 15.35% | 35.88% | 18.38% | 53.0705 | 1167.35 |
| ordinary/B2_10 | -15.19% | 14.28% | 33.54% | 16.89% | 33.3233 | 923.702 |
| ordinary/VOL_05 | -13.94% | 15.29% | 29.09% | 15.94% | 5.71441 | 105.785 |
| ordinary/VOL_10 | -14.46% | 16.04% | 31.99% | 16.57% | 3.54458 | 65.5761 |
| stressed/B2_05 | -17.28% | 15.35% | 35.89% | 18.94% | 53.1418 | 1947.43 |
| stressed/B2_10 | -15.64% | 14.28% | 33.54% | 17.24% | 33.3683 | 1416.28 |
| stressed/VOL_05 | -14.02% | 15.29% | 29.09% | 15.97% | 5.71798 | 192.112 |
| stressed/VOL_10 | -14.51% | 16.03% | 31.99% | 16.58% | 3.54922 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.83% | 0.0429411 |
| calibrated | 74.77% | 0.0490717 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4285 | 2343 | 1942 | 48.48% |
| 60m | perp_synchronized_clock | 4285 | 2343 | 1942 | 48.48% |
| 60m | combined_synchronized_clock | 4285 | 2291 | 1994 | 49.06% |
| 15m | perp_original_clock | 4285 | 2343 | 1942 | 47.76% |
| 15m | perp_synchronized_clock | 4285 | 2343 | 1942 | 47.76% |
| 15m | combined_synchronized_clock | 4285 | 2291 | 1994 | 47.05% |

## Data usability pilots

- Options: 1600 captures; usable 7d RR25 in 1405, usable 30d RR25 in 717; 1249 valid hourly changes.
- Liquidations: 3146 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4283}`.
- Exchange stress: 3202/3202 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2150}`. Ratings: `{"low": 2150}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
