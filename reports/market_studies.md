# Market studies

Generated 2026-12-30T21:04:54.906Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 403 | 240 | 240 |
| range | collecting (descriptive) | 403 | 222 | 216 |
| state | collecting (descriptive) | 1612 | 532 | 527 |
| paired | collecting (descriptive) | 6445 | 4332 | 4327 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.235468 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00497796 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00123318 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00236885 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.71% | 15.26% | 35.82% | 18.38% | 52.7268 | 1167.35 |
| ordinary/B2_10 | -15.34% | 14.21% | 33.51% | 16.89% | 33.1026 | 923.702 |
| ordinary/VOL_05 | -14.08% | 15.21% | 29.09% | 15.94% | 5.67652 | 105.785 |
| ordinary/VOL_10 | -14.58% | 15.94% | 31.93% | 16.57% | 3.52138 | 65.5761 |
| stressed/B2_05 | -17.41% | 15.27% | 35.82% | 18.94% | 52.7996 | 1947.43 |
| stressed/B2_10 | -15.78% | 14.20% | 33.52% | 17.24% | 33.1479 | 1416.28 |
| stressed/VOL_05 | -14.16% | 15.20% | 29.09% | 15.97% | 5.68008 | 192.112 |
| stressed/VOL_10 | -14.63% | 15.94% | 31.94% | 16.58% | 3.52599 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.07% | 0.0430336 |
| calibrated | 75.00% | 0.049171 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4327 | 2360 | 1967 | 48.47% |
| 60m | perp_synchronized_clock | 4327 | 2360 | 1967 | 48.47% |
| 60m | combined_synchronized_clock | 4327 | 2308 | 2019 | 49.05% |
| 15m | perp_original_clock | 4327 | 2360 | 1967 | 47.80% |
| 15m | perp_synchronized_clock | 4327 | 2360 | 1967 | 47.80% |
| 15m | combined_synchronized_clock | 4327 | 2308 | 2019 | 47.10% |

## Data usability pilots

- Options: 1610 captures; usable 7d RR25 in 1413, usable 30d RR25 in 717; 1255 valid hourly changes.
- Liquidations: 3179 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4327}`.
- Exchange stress: 3223/3223 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2171}`. Ratings: `{"low": 2171}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
