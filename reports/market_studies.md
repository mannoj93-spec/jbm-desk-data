# Market studies

Generated 2026-12-23T20:22:25.196Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 361 | 198 | 198 |
| range | collecting (descriptive) | 361 | 188 | 181 |
| state | collecting (descriptive) | 1443 | 438 | 434 |
| paired | collecting (descriptive) | 5770 | 3658 | 3652 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.00826306 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00379804 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00224128 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00277245 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.18% | 15.74% | 36.83% | 18.38% | 53.2366 | 1089.34 |
| ordinary/B2_10 | -15.90% | 14.31% | 34.07% | 16.89% | 33.1628 | 857.11 |
| ordinary/VOL_05 | -14.57% | 16.03% | 29.95% | 15.94% | 5.79329 | 98.0562 |
| ordinary/VOL_10 | -15.12% | 16.64% | 32.79% | 16.57% | 3.87288 | 65.5761 |
| stressed/B2_05 | -17.82% | 15.75% | 36.84% | 18.94% | 53.3002 | 1806.73 |
| stressed/B2_10 | -16.30% | 14.29% | 34.07% | 17.24% | 33.207 | 1305.5 |
| stressed/VOL_05 | -14.64% | 16.02% | 29.95% | 15.97% | 5.79679 | 178.068 |
| stressed/VOL_10 | -15.17% | 16.63% | 32.80% | 16.58% | 3.87792 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.82% | 0.0410311 |
| calibrated | 74.03% | 0.0471329 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3652 | 2032 | 1620 | 48.43% |
| 60m | perp_synchronized_clock | 3652 | 2032 | 1620 | 48.43% |
| 60m | combined_synchronized_clock | 3652 | 1990 | 1662 | 49.15% |
| 15m | perp_original_clock | 3652 | 2032 | 1620 | 48.13% |
| 15m | perp_synchronized_clock | 3652 | 2032 | 1620 | 48.13% |
| 15m | combined_synchronized_clock | 3652 | 1990 | 1662 | 47.44% |

## Data usability pilots

- Options: 1442 captures; usable 7d RR25 in 1265, usable 30d RR25 in 585; 1139 valid hourly changes.
- Liquidations: 2672 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3651}`.
- Exchange stress: 2885/2885 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1833}`. Ratings: `{"low": 1833}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
