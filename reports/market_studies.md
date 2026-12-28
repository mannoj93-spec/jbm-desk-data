# Market studies

Generated 2026-12-28T13:34:12.010Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 389 | 226 | 226 |
| range | collecting (descriptive) | 389 | 211 | 204 |
| state | collecting (descriptive) | 1556 | 497 | 493 |
| paired | collecting (descriptive) | 6223 | 4111 | 4106 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.151539 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00435787 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00122733 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00210058 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.75% | 15.60% | 36.18% | 18.38% | 54.0962 | 1162.64 |
| ordinary/B2_10 | -15.50% | 14.46% | 33.63% | 16.89% | 34.1537 | 923.702 |
| ordinary/VOL_05 | -14.22% | 15.56% | 29.29% | 15.94% | 5.42813 | 98.0562 |
| ordinary/VOL_10 | -14.71% | 16.32% | 32.20% | 16.57% | 3.63183 | 65.5761 |
| stressed/B2_05 | -17.45% | 15.60% | 36.19% | 18.94% | 54.1623 | 1938.92 |
| stressed/B2_10 | -15.94% | 14.45% | 33.63% | 17.24% | 34.1973 | 1416.28 |
| stressed/VOL_05 | -14.29% | 15.56% | 29.29% | 15.97% | 5.43148 | 178.068 |
| stressed/VOL_10 | -14.76% | 16.32% | 32.21% | 16.58% | 3.63657 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.02% | 0.0423585 |
| calibrated | 75.49% | 0.0484488 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4106 | 2254 | 1852 | 48.40% |
| 60m | perp_synchronized_clock | 4106 | 2254 | 1852 | 48.40% |
| 60m | combined_synchronized_clock | 4106 | 2204 | 1902 | 48.87% |
| 15m | perp_original_clock | 4106 | 2254 | 1852 | 47.87% |
| 15m | perp_synchronized_clock | 4106 | 2254 | 1852 | 47.87% |
| 15m | combined_synchronized_clock | 4106 | 2204 | 1902 | 47.01% |

## Data usability pilots

- Options: 1555 captures; usable 7d RR25 in 1366, usable 30d RR25 in 675; 1221 valid hourly changes.
- Liquidations: 3011 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4103}`.
- Exchange stress: 3112/3112 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2060}`. Ratings: `{"low": 2060}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
