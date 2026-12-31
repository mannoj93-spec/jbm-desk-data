# Market studies

Generated 2026-12-31T08:28:21.530Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 406 | 243 | 243 |
| range | collecting (descriptive) | 406 | 225 | 218 |
| state | collecting (descriptive) | 1623 | 540 | 537 |
| paired | collecting (descriptive) | 6490 | 4377 | 4372 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.375228 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00477855 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121682 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00214433 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.53% | 15.61% | 35.72% | 18.38% | 52.773 | 1174.54 |
| ordinary/B2_10 | -14.03% | 14.69% | 33.44% | 16.89% | 33.445 | 934.11 |
| ordinary/VOL_05 | -12.68% | 15.64% | 29.09% | 15.94% | 5.63852 | 105.785 |
| ordinary/VOL_10 | -13.40% | 16.21% | 31.88% | 16.57% | 3.49815 | 65.5761 |
| stressed/B2_05 | -16.25% | 15.61% | 35.72% | 18.94% | 52.8456 | 1960.37 |
| stressed/B2_10 | -14.49% | 14.68% | 33.45% | 17.24% | 33.4894 | 1435.1 |
| stressed/VOL_05 | -12.76% | 15.63% | 29.09% | 15.97% | 5.64206 | 192.112 |
| stressed/VOL_10 | -13.45% | 16.21% | 31.88% | 16.58% | 3.50273 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.85% | 0.0430845 |
| calibrated | 75.23% | 0.0492352 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4372 | 2386 | 1986 | 48.53% |
| 60m | perp_synchronized_clock | 4372 | 2386 | 1986 | 48.53% |
| 60m | combined_synchronized_clock | 4372 | 2332 | 2040 | 49.01% |
| 15m | perp_original_clock | 4372 | 2386 | 1986 | 47.82% |
| 15m | perp_synchronized_clock | 4372 | 2386 | 1986 | 47.82% |
| 15m | combined_synchronized_clock | 4372 | 2332 | 2040 | 47.04% |

## Data usability pilots

- Options: 1622 captures; usable 7d RR25 in 1414, usable 30d RR25 in 717; 1256 valid hourly changes.
- Liquidations: 3212 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4371}`.
- Exchange stress: 3245/3245 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2193}`. Ratings: `{"low": 2193}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
