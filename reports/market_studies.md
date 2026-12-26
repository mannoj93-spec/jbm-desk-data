# Market studies

Generated 2026-12-26T14:33:50.251Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 377 | 214 | 214 |
| range | collecting (descriptive) | 377 | 201 | 196 |
| state | collecting (descriptive) | 1509 | 469 | 468 |
| paired | collecting (descriptive) | 6035 | 3923 | 3918 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.233226 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00424165 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00141372 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00280755 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.35% | 15.82% | 36.29% | 18.38% | 53.4297 | 1125.61 |
| ordinary/B2_10 | -14.87% | 14.59% | 33.65% | 16.89% | 33.8569 | 890.3 |
| ordinary/VOL_05 | -13.81% | 15.88% | 29.56% | 15.94% | 5.58 | 98.0562 |
| ordinary/VOL_10 | -14.22% | 16.63% | 32.44% | 16.57% | 3.73223 | 65.5761 |
| stressed/B2_05 | -17.01% | 15.82% | 36.30% | 18.94% | 53.4964 | 1872.17 |
| stressed/B2_10 | -15.30% | 14.58% | 33.65% | 17.24% | 33.9008 | 1365.56 |
| stressed/VOL_05 | -13.88% | 15.88% | 29.56% | 15.97% | 5.58342 | 178.068 |
| stressed/VOL_10 | -14.27% | 16.62% | 32.45% | 16.58% | 3.7371 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.96% | 0.0426213 |
| calibrated | 74.49% | 0.0486661 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3918 | 2155 | 1763 | 48.26% |
| 60m | perp_synchronized_clock | 3918 | 2155 | 1763 | 48.26% |
| 60m | combined_synchronized_clock | 3918 | 2107 | 1811 | 48.98% |
| 15m | perp_original_clock | 3918 | 2155 | 1763 | 47.89% |
| 15m | perp_synchronized_clock | 3918 | 2155 | 1763 | 47.89% |
| 15m | combined_synchronized_clock | 3918 | 2107 | 1811 | 47.03% |

## Data usability pilots

- Options: 1508 captures; usable 7d RR25 in 1319, usable 30d RR25 in 628; 1186 valid hourly changes.
- Liquidations: 2870 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3915}`.
- Exchange stress: 3018/3018 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1966}`. Ratings: `{"low": 1966}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
