# Market studies

Generated 2026-12-27T23:33:39.741Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 385 | 222 | 222 |
| range | collecting (descriptive) | 385 | 207 | 202 |
| state | collecting (descriptive) | 1542 | 488 | 486 |
| paired | collecting (descriptive) | 6167 | 4055 | 4050 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.214618 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00433017 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00126906 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00225309 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.82% | 15.59% | 36.30% | 18.38% | 54.0854 | 1153.95 |
| ordinary/B2_10 | -14.41% | 14.38% | 33.66% | 16.89% | 34.4665 | 923.702 |
| ordinary/VOL_05 | -13.48% | 15.62% | 29.38% | 15.94% | 5.47776 | 98.0562 |
| ordinary/VOL_10 | -13.83% | 16.36% | 32.28% | 16.57% | 3.66464 | 65.5761 |
| stressed/B2_05 | -16.51% | 15.59% | 36.31% | 18.94% | 54.1512 | 1923.27 |
| stressed/B2_10 | -14.86% | 14.37% | 33.67% | 17.24% | 34.5096 | 1416.28 |
| stressed/VOL_05 | -13.55% | 15.61% | 29.38% | 15.97% | 5.48113 | 178.068 |
| stressed/VOL_10 | -13.88% | 16.35% | 32.29% | 16.58% | 3.66942 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.76% | 0.0423542 |
| calibrated | 75.25% | 0.0484339 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4050 | 2228 | 1822 | 48.34% |
| 60m | perp_synchronized_clock | 4050 | 2228 | 1822 | 48.34% |
| 60m | combined_synchronized_clock | 4050 | 2178 | 1872 | 48.85% |
| 15m | perp_original_clock | 4050 | 2228 | 1822 | 47.89% |
| 15m | perp_synchronized_clock | 4050 | 2228 | 1822 | 47.89% |
| 15m | combined_synchronized_clock | 4050 | 2178 | 1872 | 47.06% |

## Data usability pilots

- Options: 1541 captures; usable 7d RR25 in 1352, usable 30d RR25 in 661; 1209 valid hourly changes.
- Liquidations: 2969 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4047}`.
- Exchange stress: 3084/3084 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2032}`. Ratings: `{"low": 2032}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
