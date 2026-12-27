# Market studies

Generated 2026-12-27T17:18:48.910Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 384 | 221 | 221 |
| range | collecting (descriptive) | 384 | 206 | 202 |
| state | collecting (descriptive) | 1536 | 485 | 482 |
| paired | collecting (descriptive) | 6142 | 4030 | 4025 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.212336 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00433017 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00132281 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00234472 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.92% | 15.62% | 36.32% | 18.38% | 54.2078 | 1153.95 |
| ordinary/B2_10 | -14.52% | 14.40% | 33.67% | 16.89% | 34.5466 | 923.702 |
| ordinary/VOL_05 | -13.55% | 15.65% | 29.40% | 15.94% | 5.49041 | 98.0562 |
| ordinary/VOL_10 | -13.91% | 16.39% | 32.30% | 16.57% | 3.67301 | 65.5761 |
| stressed/B2_05 | -16.62% | 15.62% | 36.32% | 18.94% | 54.273 | 1923.27 |
| stressed/B2_10 | -14.97% | 14.39% | 33.67% | 17.24% | 34.5895 | 1416.28 |
| stressed/VOL_05 | -13.62% | 15.64% | 29.40% | 15.97% | 5.49379 | 178.068 |
| stressed/VOL_10 | -13.96% | 16.38% | 32.31% | 16.58% | 3.6778 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.76% | 0.0423542 |
| calibrated | 75.25% | 0.0484339 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4025 | 2217 | 1808 | 48.35% |
| 60m | perp_synchronized_clock | 4025 | 2217 | 1808 | 48.35% |
| 60m | combined_synchronized_clock | 4025 | 2166 | 1859 | 48.89% |
| 15m | perp_original_clock | 4025 | 2217 | 1808 | 47.77% |
| 15m | perp_synchronized_clock | 4025 | 2217 | 1808 | 47.77% |
| 15m | combined_synchronized_clock | 4025 | 2166 | 1859 | 46.95% |

## Data usability pilots

- Options: 1535 captures; usable 7d RR25 in 1346, usable 30d RR25 in 655; 1205 valid hourly changes.
- Liquidations: 2951 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4023}`.
- Exchange stress: 3071/3071 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2019}`. Ratings: `{"low": 2019}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
