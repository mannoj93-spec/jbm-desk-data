# Market studies

Generated 2026-12-26T09:33:40.970Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 376 | 213 | 213 |
| range | collecting (descriptive) | 376 | 200 | 195 |
| state | collecting (descriptive) | 1504 | 468 | 465 |
| paired | collecting (descriptive) | 6015 | 3903 | 3898 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.228445 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00422569 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00156597 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00282196 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.40% | 15.85% | 36.29% | 18.38% | 53.1185 | 1118.23 |
| ordinary/B2_10 | -14.93% | 14.62% | 33.65% | 16.89% | 33.9337 | 890.3 |
| ordinary/VOL_05 | -13.85% | 15.92% | 29.58% | 15.94% | 5.59262 | 98.0562 |
| ordinary/VOL_10 | -14.26% | 16.66% | 32.46% | 16.57% | 3.74056 | 65.5761 |
| stressed/B2_05 | -17.06% | 15.86% | 36.29% | 18.94% | 53.1857 | 1858.86 |
| stressed/B2_10 | -15.35% | 14.61% | 33.65% | 17.24% | 33.9775 | 1365.56 |
| stressed/VOL_05 | -13.92% | 15.91% | 29.58% | 15.97% | 5.59604 | 178.068 |
| stressed/VOL_10 | -14.31% | 16.66% | 32.47% | 16.58% | 3.74544 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.82% | 0.0426177 |
| calibrated | 74.36% | 0.0486558 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3898 | 2145 | 1753 | 48.16% |
| 60m | perp_synchronized_clock | 3898 | 2145 | 1753 | 48.16% |
| 60m | combined_synchronized_clock | 3898 | 2097 | 1801 | 48.88% |
| 15m | perp_original_clock | 3898 | 2145 | 1753 | 47.79% |
| 15m | perp_synchronized_clock | 3898 | 2145 | 1753 | 47.79% |
| 15m | combined_synchronized_clock | 3898 | 2097 | 1801 | 46.92% |

## Data usability pilots

- Options: 1503 captures; usable 7d RR25 in 1314, usable 30d RR25 in 623; 1182 valid hourly changes.
- Liquidations: 2855 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3895}`.
- Exchange stress: 3008/3008 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1956}`. Ratings: `{"low": 1956}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
