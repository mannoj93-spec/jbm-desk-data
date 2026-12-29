# Market studies

Generated 2026-12-29T18:04:58.141Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 396 | 233 | 233 |
| range | collecting (descriptive) | 396 | 215 | 212 |
| state | collecting (descriptive) | 1585 | 513 | 510 |
| paired | collecting (descriptive) | 6337 | 4224 | 4219 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.21467 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480791 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00113034 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00231097 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.84% | 15.43% | 35.97% | 18.38% | 53.5315 | 1167.35 |
| ordinary/B2_10 | -15.49% | 14.34% | 33.57% | 16.89% | 33.6195 | 923.702 |
| ordinary/VOL_05 | -14.22% | 15.37% | 29.13% | 15.94% | 5.34327 | 98.0562 |
| ordinary/VOL_10 | -14.70% | 16.13% | 32.06% | 16.57% | 3.57574 | 65.5761 |
| stressed/B2_05 | -17.54% | 15.43% | 35.98% | 18.94% | 53.6007 | 1947.43 |
| stressed/B2_10 | -15.93% | 14.33% | 33.58% | 17.24% | 33.6641 | 1416.28 |
| stressed/VOL_05 | -14.29% | 15.36% | 29.14% | 15.97% | 5.34659 | 178.068 |
| stressed/VOL_10 | -14.75% | 16.13% | 32.07% | 16.58% | 3.58041 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.06% | 0.0428436 |
| calibrated | 75.00% | 0.0489673 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4219 | 2311 | 1908 | 48.38% |
| 60m | perp_synchronized_clock | 4219 | 2311 | 1908 | 48.38% |
| 60m | combined_synchronized_clock | 4219 | 2259 | 1960 | 48.92% |
| 15m | perp_original_clock | 4219 | 2311 | 1908 | 47.81% |
| 15m | perp_synchronized_clock | 4219 | 2311 | 1908 | 47.81% |
| 15m | combined_synchronized_clock | 4219 | 2259 | 1960 | 47.06% |

## Data usability pilots

- Options: 1583 captures; usable 7d RR25 in 1393, usable 30d RR25 in 703; 1237 valid hourly changes.
- Liquidations: 3098 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4219}`.
- Exchange stress: 3169/3169 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2117}`. Ratings: `{"low": 2117}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
