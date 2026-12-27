# Market studies

Generated 2026-12-27T07:18:39.045Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 381 | 218 | 218 |
| range | collecting (descriptive) | 381 | 204 | 200 |
| state | collecting (descriptive) | 1526 | 479 | 476 |
| paired | collecting (descriptive) | 6102 | 3990 | 3985 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.218655 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00430191 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00132787 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00258783 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.28% | 15.68% | 36.32% | 18.38% | 53.9241 | 1142.61 |
| ordinary/B2_10 | -14.84% | 14.47% | 33.69% | 16.89% | 34.7875 | 923.702 |
| ordinary/VOL_05 | -13.77% | 15.74% | 29.47% | 15.94% | 5.52852 | 98.0562 |
| ordinary/VOL_10 | -14.17% | 16.48% | 32.36% | 16.57% | 3.69822 | 65.5761 |
| stressed/B2_05 | -16.97% | 15.69% | 36.32% | 18.94% | 53.9897 | 1902.81 |
| stressed/B2_10 | -15.29% | 14.46% | 33.70% | 17.24% | 34.8299 | 1416.28 |
| stressed/VOL_05 | -13.84% | 15.73% | 29.47% | 15.97% | 5.53192 | 178.068 |
| stressed/VOL_10 | -14.22% | 16.47% | 32.37% | 16.58% | 3.70304 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.50% | 0.0424127 |
| calibrated | 75.00% | 0.0484817 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3985 | 2197 | 1788 | 48.25% |
| 60m | perp_synchronized_clock | 3985 | 2197 | 1788 | 48.25% |
| 60m | combined_synchronized_clock | 3985 | 2148 | 1837 | 48.88% |
| 15m | perp_original_clock | 3985 | 2197 | 1788 | 47.88% |
| 15m | perp_synchronized_clock | 3985 | 2197 | 1788 | 47.88% |
| 15m | combined_synchronized_clock | 3985 | 2148 | 1837 | 47.07% |

## Data usability pilots

- Options: 1525 captures; usable 7d RR25 in 1336, usable 30d RR25 in 645; 1195 valid hourly changes.
- Liquidations: 2921 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3983}`.
- Exchange stress: 3051/3051 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1999}`. Ratings: `{"low": 1999}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
