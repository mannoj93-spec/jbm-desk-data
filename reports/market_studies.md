# Market studies

Generated 2026-12-26T22:49:20.420Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 379 | 216 | 216 |
| range | collecting (descriptive) | 379 | 202 | 198 |
| state | collecting (descriptive) | 1517 | 474 | 472 |
| paired | collecting (descriptive) | 6068 | 3956 | 3950 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.22137 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00427308 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00142461 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00265823 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.22% | 15.76% | 36.32% | 18.38% | 53.4839 | 1130.89 |
| ordinary/B2_10 | -14.78% | 14.53% | 33.67% | 16.89% | 34.2575 | 911.774 |
| ordinary/VOL_05 | -13.74% | 15.81% | 29.51% | 15.94% | 5.55331 | 98.0562 |
| ordinary/VOL_10 | -14.14% | 16.56% | 32.40% | 16.57% | 3.71459 | 65.5761 |
| stressed/B2_05 | -16.90% | 15.76% | 36.32% | 18.94% | 53.5509 | 1881.68 |
| stressed/B2_10 | -15.21% | 14.52% | 33.68% | 17.24% | 34.3011 | 1394.71 |
| stressed/VOL_05 | -13.81% | 15.81% | 29.51% | 15.97% | 5.55672 | 178.068 |
| stressed/VOL_10 | -14.19% | 16.55% | 32.41% | 16.58% | 3.71944 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.23% | 0.0425289 |
| calibrated | 74.75% | 0.048587 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3950 | 2173 | 1777 | 48.32% |
| 60m | perp_synchronized_clock | 3950 | 2173 | 1777 | 48.32% |
| 60m | combined_synchronized_clock | 3950 | 2125 | 1825 | 48.99% |
| 15m | perp_original_clock | 3950 | 2173 | 1777 | 47.86% |
| 15m | perp_synchronized_clock | 3950 | 2173 | 1777 | 47.86% |
| 15m | combined_synchronized_clock | 3950 | 2125 | 1825 | 47.01% |

## Data usability pilots

- Options: 1516 captures; usable 7d RR25 in 1327, usable 30d RR25 in 636; 1189 valid hourly changes.
- Liquidations: 2894 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3947}`.
- Exchange stress: 3034/3034 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1982}`. Ratings: `{"low": 1982}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
