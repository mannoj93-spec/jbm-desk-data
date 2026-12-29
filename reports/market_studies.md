# Market studies

Generated 2026-12-29T05:18:27.664Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 393 | 230 | 230 |
| range | collecting (descriptive) | 393 | 213 | 209 |
| state | collecting (descriptive) | 1572 | 506 | 504 |
| paired | collecting (descriptive) | 6286 | 4173 | 4168 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.249121 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00442203 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00120551 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00229427 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.34% | 15.50% | 36.04% | 18.38% | 53.6218 | 1162.64 |
| ordinary/B2_10 | -14.93% | 14.39% | 33.60% | 16.89% | 33.8473 | 923.702 |
| ordinary/VOL_05 | -13.83% | 15.45% | 29.20% | 15.94% | 5.37944 | 98.0562 |
| ordinary/VOL_10 | -14.25% | 16.22% | 32.12% | 16.57% | 3.59966 | 65.5761 |
| stressed/B2_05 | -17.04% | 15.50% | 36.04% | 18.94% | 53.6902 | 1938.92 |
| stressed/B2_10 | -15.37% | 14.38% | 33.60% | 17.24% | 33.8915 | 1416.28 |
| stressed/VOL_05 | -13.90% | 15.45% | 29.20% | 15.97% | 5.38278 | 178.068 |
| stressed/VOL_10 | -14.29% | 16.21% | 32.13% | 16.58% | 3.60436 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.64% | 0.0426245 |
| calibrated | 76.08% | 0.0487375 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4168 | 2285 | 1883 | 48.32% |
| 60m | perp_synchronized_clock | 4168 | 2285 | 1883 | 48.32% |
| 60m | combined_synchronized_clock | 4168 | 2232 | 1936 | 48.84% |
| 15m | perp_original_clock | 4168 | 2285 | 1883 | 47.79% |
| 15m | perp_synchronized_clock | 4168 | 2285 | 1883 | 47.79% |
| 15m | combined_synchronized_clock | 4168 | 2232 | 1936 | 46.95% |

## Data usability pilots

- Options: 1571 captures; usable 7d RR25 in 1382, usable 30d RR25 in 691; 1232 valid hourly changes.
- Liquidations: 3059 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4167}`.
- Exchange stress: 3143/3143 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2091}`. Ratings: `{"low": 2091}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
