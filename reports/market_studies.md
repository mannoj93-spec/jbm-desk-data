# Market studies

Generated 2026-12-28T06:57:33.093Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 387 | 224 | 224 |
| range | collecting (descriptive) | 387 | 209 | 204 |
| state | collecting (descriptive) | 1549 | 492 | 490 |
| paired | collecting (descriptive) | 6196 | 4084 | 4078 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.162531 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00435787 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00124245 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00226827 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.69% | 15.67% | 36.26% | 18.38% | 54.335 | 1162.64 |
| ordinary/B2_10 | -15.42% | 14.52% | 33.65% | 16.89% | 34.3079 | 923.702 |
| ordinary/VOL_05 | -14.17% | 15.63% | 29.33% | 15.94% | 5.45266 | 98.0562 |
| ordinary/VOL_10 | -14.64% | 16.40% | 32.24% | 16.57% | 3.64803 | 65.5761 |
| stressed/B2_05 | -17.39% | 15.67% | 36.26% | 18.94% | 54.4 | 1938.92 |
| stressed/B2_10 | -15.86% | 14.51% | 33.65% | 17.24% | 34.3513 | 1416.28 |
| stressed/VOL_05 | -14.24% | 15.62% | 29.34% | 15.97% | 5.45603 | 178.068 |
| stressed/VOL_10 | -14.69% | 16.39% | 32.25% | 16.58% | 3.6528 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.02% | 0.0423585 |
| calibrated | 75.49% | 0.0484488 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4078 | 2240 | 1838 | 48.35% |
| 60m | perp_synchronized_clock | 4078 | 2240 | 1838 | 48.35% |
| 60m | combined_synchronized_clock | 4078 | 2188 | 1890 | 48.86% |
| 15m | perp_original_clock | 4078 | 2240 | 1838 | 47.86% |
| 15m | perp_synchronized_clock | 4078 | 2240 | 1838 | 47.86% |
| 15m | combined_synchronized_clock | 4078 | 2188 | 1890 | 47.03% |

## Data usability pilots

- Options: 1548 captures; usable 7d RR25 in 1359, usable 30d RR25 in 668; 1216 valid hourly changes.
- Liquidations: 2990 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4075}`.
- Exchange stress: 3098/3098 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2046}`. Ratings: `{"low": 2046}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
