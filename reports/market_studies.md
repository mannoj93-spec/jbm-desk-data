# Market studies

Generated 2026-12-31T00:49:17.058Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 404 | 241 | 241 |
| range | collecting (descriptive) | 404 | 223 | 216 |
| state | collecting (descriptive) | 1615 | 534 | 531 |
| paired | collecting (descriptive) | 6460 | 4347 | 4342 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.371988 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00497796 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00134688 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00221672 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.77% | 15.64% | 35.80% | 18.38% | 52.6128 | 1167.35 |
| ordinary/B2_10 | -14.26% | 14.71% | 33.51% | 16.89% | 33.0294 | 923.702 |
| ordinary/VOL_05 | -13.05% | 15.62% | 29.09% | 15.94% | 5.66396 | 105.785 |
| ordinary/VOL_10 | -13.71% | 16.22% | 31.91% | 16.57% | 3.51369 | 65.5761 |
| stressed/B2_05 | -16.47% | 15.64% | 35.80% | 18.94% | 52.686 | 1947.43 |
| stressed/B2_10 | -14.71% | 14.70% | 33.51% | 17.24% | 33.0748 | 1416.28 |
| stressed/VOL_05 | -13.12% | 15.62% | 29.09% | 15.97% | 5.66751 | 192.112 |
| stressed/VOL_10 | -13.76% | 16.22% | 31.92% | 16.58% | 3.51828 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.07% | 0.0430336 |
| calibrated | 75.00% | 0.049171 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4342 | 2368 | 1974 | 48.56% |
| 60m | perp_synchronized_clock | 4342 | 2368 | 1974 | 48.56% |
| 60m | combined_synchronized_clock | 4342 | 2318 | 2024 | 49.09% |
| 15m | perp_original_clock | 4342 | 2368 | 1974 | 47.85% |
| 15m | perp_synchronized_clock | 4342 | 2368 | 1974 | 47.85% |
| 15m | combined_synchronized_clock | 4342 | 2318 | 2024 | 47.15% |

## Data usability pilots

- Options: 1614 captures; usable 7d RR25 in 1414, usable 30d RR25 in 717; 1256 valid hourly changes.
- Liquidations: 3188 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4339}`.
- Exchange stress: 3230/3230 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2178}`. Ratings: `{"low": 2178}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
