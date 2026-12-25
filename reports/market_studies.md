# Market studies

Generated 2026-12-25T14:35:37.843Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 371 | 208 | 208 |
| range | collecting (descriptive) | 371 | 196 | 191 |
| state | collecting (descriptive) | 1485 | 458 | 457 |
| paired | collecting (descriptive) | 5939 | 3827 | 3822 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.279572 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.0041005 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00117483 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00276361 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.00% | 15.87% | 36.44% | 18.38% | 53.1563 | 1108.45 |
| ordinary/B2_10 | -14.39% | 14.58% | 33.76% | 16.89% | 33.6221 | 878.107 |
| ordinary/VOL_05 | -13.45% | 16.00% | 29.70% | 15.94% | 5.65877 | 98.0562 |
| ordinary/VOL_10 | -13.79% | 16.72% | 32.56% | 16.57% | 3.78427 | 65.5761 |
| stressed/B2_05 | -16.65% | 15.88% | 36.44% | 18.94% | 53.2221 | 1841.21 |
| stressed/B2_10 | -14.81% | 14.57% | 33.77% | 17.24% | 33.6658 | 1343.5 |
| stressed/VOL_05 | -13.52% | 16.00% | 29.70% | 15.97% | 5.66222 | 178.068 |
| stressed/VOL_10 | -13.84% | 16.72% | 32.57% | 16.58% | 3.7892 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.25% | 0.0422335 |
| calibrated | 74.35% | 0.0482491 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3822 | 2103 | 1719 | 48.07% |
| 60m | perp_synchronized_clock | 3822 | 2103 | 1719 | 48.07% |
| 60m | combined_synchronized_clock | 3822 | 2058 | 1764 | 48.79% |
| 15m | perp_original_clock | 3822 | 2103 | 1719 | 47.79% |
| 15m | perp_synchronized_clock | 3822 | 2103 | 1719 | 47.79% |
| 15m | combined_synchronized_clock | 3822 | 2058 | 1764 | 47.08% |

## Data usability pilots

- Options: 1484 captures; usable 7d RR25 in 1295, usable 30d RR25 in 605; 1164 valid hourly changes.
- Liquidations: 2798 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3819}`.
- Exchange stress: 2970/2970 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1918}`. Ratings: `{"low": 1918}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
