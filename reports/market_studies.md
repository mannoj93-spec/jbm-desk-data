# Market studies

Generated 2026-12-28T18:19:05.919Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 390 | 227 | 227 |
| range | collecting (descriptive) | 390 | 212 | 206 |
| state | collecting (descriptive) | 1561 | 500 | 497 |
| paired | collecting (descriptive) | 6242 | 4130 | 4125 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.174038 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00438504 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00120376 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00204545 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.66% | 15.58% | 36.15% | 18.38% | 53.9761 | 1162.64 |
| ordinary/B2_10 | -15.36% | 14.44% | 33.62% | 16.89% | 34.0763 | 923.702 |
| ordinary/VOL_05 | -14.13% | 15.53% | 29.27% | 15.94% | 5.4158 | 98.0562 |
| ordinary/VOL_10 | -14.60% | 16.30% | 32.18% | 16.57% | 3.62369 | 65.5761 |
| stressed/B2_05 | -17.35% | 15.58% | 36.15% | 18.94% | 54.0429 | 1938.92 |
| stressed/B2_10 | -15.81% | 14.43% | 33.63% | 17.24% | 34.12 | 1416.28 |
| stressed/VOL_05 | -14.20% | 15.53% | 29.27% | 15.97% | 5.41915 | 178.068 |
| stressed/VOL_10 | -14.65% | 16.29% | 32.19% | 16.58% | 3.62843 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.27% | 0.0424254 |
| calibrated | 75.73% | 0.0485261 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4125 | 2265 | 1860 | 48.34% |
| 60m | perp_synchronized_clock | 4125 | 2265 | 1860 | 48.34% |
| 60m | combined_synchronized_clock | 4125 | 2214 | 1911 | 48.78% |
| 15m | perp_original_clock | 4125 | 2265 | 1860 | 47.86% |
| 15m | perp_synchronized_clock | 4125 | 2265 | 1860 | 47.86% |
| 15m | combined_synchronized_clock | 4125 | 2214 | 1911 | 46.97% |

## Data usability pilots

- Options: 1560 captures; usable 7d RR25 in 1371, usable 30d RR25 in 680; 1226 valid hourly changes.
- Liquidations: 3026 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4123}`.
- Exchange stress: 3121/3121 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2069}`. Ratings: `{"low": 2069}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
