# Market studies

Generated 2027-01-01T08:03:31.760Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 412 | 248 | 248 |
| range | collecting (descriptive) | 412 | 230 | 224 |
| state | collecting (descriptive) | 1647 | 548 | 547 |
| paired | collecting (descriptive) | 6585 | 4472 | 4467 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.418709 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00484889 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00120389 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00216868 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.36% | 15.59% | 35.57% | 18.38% | 53.0744 | 1190.69 |
| ordinary/B2_10 | -14.69% | 14.63% | 33.28% | 16.89% | 33.0758 | 934.11 |
| ordinary/VOL_05 | -13.66% | 15.68% | 29.09% | 15.94% | 5.57636 | 105.785 |
| ordinary/VOL_10 | -14.22% | 16.19% | 31.79% | 16.57% | 3.46014 | 65.5761 |
| stressed/B2_05 | -17.08% | 15.60% | 35.57% | 18.94% | 53.1469 | 1989.5 |
| stressed/B2_10 | -15.14% | 14.62% | 33.28% | 17.24% | 33.1208 | 1435.1 |
| stressed/VOL_05 | -13.74% | 15.68% | 29.10% | 15.97% | 5.57988 | 192.112 |
| stressed/VOL_10 | -14.27% | 16.18% | 31.80% | 16.58% | 3.46467 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.11% | 0.0433704 |
| calibrated | 75.89% | 0.049563 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4467 | 2433 | 2034 | 48.75% |
| 60m | perp_synchronized_clock | 4467 | 2433 | 2034 | 48.75% |
| 60m | combined_synchronized_clock | 4467 | 2370 | 2097 | 49.20% |
| 15m | perp_original_clock | 4467 | 2433 | 2034 | 48.01% |
| 15m | perp_synchronized_clock | 4467 | 2433 | 2034 | 48.01% |
| 15m | combined_synchronized_clock | 4467 | 2370 | 2097 | 47.13% |

## Data usability pilots

- Options: 1645 captures; usable 7d RR25 in 1427, usable 30d RR25 in 717; 1262 valid hourly changes.
- Liquidations: 3284 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4467}`.
- Exchange stress: 3293/3293 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2241}`. Ratings: `{"low": 2241}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
