# Market studies

Generated 2026-12-31T22:15:13.242Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 409 | 246 | 246 |
| range | collecting (descriptive) | 409 | 228 | 222 |
| state | collecting (descriptive) | 1637 | 544 | 542 |
| paired | collecting (descriptive) | 6546 | 4432 | 4427 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.406739 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00482075 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121325 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00221651 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.32% | 15.65% | 35.63% | 18.38% | 52.9724 | 1184.59 |
| ordinary/B2_10 | -14.67% | 14.69% | 33.34% | 16.89% | 33.2216 | 934.11 |
| ordinary/VOL_05 | -13.63% | 15.74% | 29.09% | 15.94% | 5.60085 | 105.785 |
| ordinary/VOL_10 | -14.20% | 16.25% | 31.83% | 16.57% | 3.47513 | 65.5761 |
| stressed/B2_05 | -17.03% | 15.66% | 35.63% | 18.94% | 53.0448 | 1978.5 |
| stressed/B2_10 | -15.12% | 14.68% | 33.35% | 17.24% | 33.2664 | 1435.1 |
| stressed/VOL_05 | -13.71% | 15.73% | 29.10% | 15.97% | 5.60438 | 192.112 |
| stressed/VOL_10 | -14.25% | 16.24% | 31.83% | 16.58% | 3.47968 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.87% | 0.0432174 |
| calibrated | 75.68% | 0.0493939 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4427 | 2410 | 2017 | 48.67% |
| 60m | perp_synchronized_clock | 4427 | 2410 | 2017 | 48.67% |
| 60m | combined_synchronized_clock | 4427 | 2353 | 2074 | 49.17% |
| 15m | perp_original_clock | 4427 | 2410 | 2017 | 48.01% |
| 15m | perp_synchronized_clock | 4427 | 2410 | 2017 | 48.01% |
| 15m | combined_synchronized_clock | 4427 | 2353 | 2074 | 47.17% |

## Data usability pilots

- Options: 1635 captures; usable 7d RR25 in 1419, usable 30d RR25 in 717; 1259 valid hourly changes.
- Liquidations: 3254 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4427}`.
- Exchange stress: 3273/3273 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2221}`. Ratings: `{"low": 2221}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
