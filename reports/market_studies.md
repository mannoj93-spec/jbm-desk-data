# Market studies

Generated 2026-12-28T21:49:28.146Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 391 | 228 | 228 |
| range | collecting (descriptive) | 391 | 212 | 207 |
| state | collecting (descriptive) | 1564 | 502 | 499 |
| paired | collecting (descriptive) | 6256 | 4143 | 4138 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.211098 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00439842 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121481 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00211455 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.51% | 15.56% | 36.11% | 18.38% | 53.8561 | 1162.64 |
| ordinary/B2_10 | -15.16% | 14.44% | 33.61% | 16.89% | 33.9988 | 923.702 |
| ordinary/VOL_05 | -13.99% | 15.51% | 29.24% | 15.94% | 5.40349 | 98.0562 |
| ordinary/VOL_10 | -14.43% | 16.28% | 32.16% | 16.57% | 3.61556 | 65.5761 |
| stressed/B2_05 | -17.21% | 15.56% | 36.11% | 18.94% | 53.9234 | 1938.92 |
| stressed/B2_10 | -15.60% | 14.42% | 33.62% | 17.24% | 34.0427 | 1416.28 |
| stressed/VOL_05 | -14.06% | 15.51% | 29.25% | 15.97% | 5.40683 | 178.068 |
| stressed/VOL_10 | -14.48% | 16.27% | 32.17% | 16.58% | 3.62028 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.40% | 0.0424674 |
| calibrated | 75.85% | 0.0485731 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4138 | 2272 | 1866 | 48.37% |
| 60m | perp_synchronized_clock | 4138 | 2272 | 1866 | 48.37% |
| 60m | combined_synchronized_clock | 4138 | 2220 | 1918 | 48.83% |
| 15m | perp_original_clock | 4138 | 2272 | 1866 | 47.84% |
| 15m | perp_synchronized_clock | 4138 | 2272 | 1866 | 47.84% |
| 15m | combined_synchronized_clock | 4138 | 2220 | 1918 | 46.98% |

## Data usability pilots

- Options: 1563 captures; usable 7d RR25 in 1374, usable 30d RR25 in 683; 1228 valid hourly changes.
- Liquidations: 3035 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4135}`.
- Exchange stress: 3128/3128 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2076}`. Ratings: `{"low": 2076}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
