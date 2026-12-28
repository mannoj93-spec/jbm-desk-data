# Market studies

Generated 2026-12-28T20:46:51.575Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 391 | 228 | 228 |
| range | collecting (descriptive) | 391 | 212 | 206 |
| state | collecting (descriptive) | 1563 | 501 | 498 |
| paired | collecting (descriptive) | 6252 | 4139 | 4134 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.211098 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00438504 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00116539 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00211659 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.51% | 15.56% | 36.11% | 18.38% | 53.8561 | 1162.64 |
| ordinary/B2_10 | -15.16% | 14.44% | 33.61% | 16.89% | 33.9988 | 923.702 |
| ordinary/VOL_05 | -13.99% | 15.51% | 29.24% | 15.94% | 5.40349 | 98.0562 |
| ordinary/VOL_10 | -14.43% | 16.28% | 32.16% | 16.57% | 3.61556 | 65.5761 |
| stressed/B2_05 | -17.21% | 15.56% | 36.11% | 18.94% | 53.9234 | 1938.92 |
| stressed/B2_10 | -15.60% | 14.42% | 33.62% | 17.24% | 34.0427 | 1416.28 |
| stressed/VOL_05 | -14.06% | 15.51% | 29.25% | 15.97% | 5.40683 | 178.068 |
| stressed/VOL_10 | -14.48% | 16.27% | 32.17% | 16.58% | 3.62028 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.27% | 0.0424254 |
| calibrated | 75.73% | 0.0485261 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4134 | 2271 | 1863 | 48.35% |
| 60m | perp_synchronized_clock | 4134 | 2271 | 1863 | 48.35% |
| 60m | combined_synchronized_clock | 4134 | 2219 | 1915 | 48.81% |
| 15m | perp_original_clock | 4134 | 2271 | 1863 | 47.82% |
| 15m | perp_synchronized_clock | 4134 | 2271 | 1863 | 47.82% |
| 15m | combined_synchronized_clock | 4134 | 2219 | 1915 | 46.96% |

## Data usability pilots

- Options: 1562 captures; usable 7d RR25 in 1373, usable 30d RR25 in 682; 1227 valid hourly changes.
- Liquidations: 3032 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4131}`.
- Exchange stress: 3126/3126 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2074}`. Ratings: `{"low": 2074}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
