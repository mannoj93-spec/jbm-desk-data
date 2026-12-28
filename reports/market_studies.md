# Market studies

Generated 2026-12-28T09:18:44.640Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 388 | 225 | 225 |
| range | collecting (descriptive) | 388 | 210 | 204 |
| state | collecting (descriptive) | 1552 | 494 | 490 |
| paired | collecting (descriptive) | 6206 | 4094 | 4089 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.14677 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00435787 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00124245 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00218574 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.77% | 15.64% | 36.22% | 18.38% | 54.2148 | 1162.64 |
| ordinary/B2_10 | -15.53% | 14.49% | 33.64% | 16.89% | 34.2303 | 923.702 |
| ordinary/VOL_05 | -14.24% | 15.60% | 29.31% | 15.94% | 5.44032 | 98.0562 |
| ordinary/VOL_10 | -14.73% | 16.36% | 32.22% | 16.57% | 3.63988 | 65.5761 |
| stressed/B2_05 | -17.47% | 15.64% | 36.22% | 18.94% | 54.2804 | 1938.92 |
| stressed/B2_10 | -15.97% | 14.48% | 33.64% | 17.24% | 34.2738 | 1416.28 |
| stressed/VOL_05 | -14.32% | 15.59% | 29.31% | 15.97% | 5.44368 | 178.068 |
| stressed/VOL_10 | -14.78% | 16.36% | 32.23% | 16.58% | 3.64463 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.02% | 0.0423585 |
| calibrated | 75.49% | 0.0484488 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4089 | 2244 | 1845 | 48.35% |
| 60m | perp_synchronized_clock | 4089 | 2244 | 1845 | 48.35% |
| 60m | combined_synchronized_clock | 4089 | 2193 | 1896 | 48.84% |
| 15m | perp_original_clock | 4089 | 2244 | 1845 | 47.86% |
| 15m | perp_synchronized_clock | 4089 | 2244 | 1845 | 47.86% |
| 15m | combined_synchronized_clock | 4089 | 2193 | 1896 | 47.01% |

## Data usability pilots

- Options: 1551 captures; usable 7d RR25 in 1362, usable 30d RR25 in 671; 1218 valid hourly changes.
- Liquidations: 2999 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4087}`.
- Exchange stress: 3103/3103 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2051}`. Ratings: `{"low": 2051}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
