# Market studies

Generated 2027-01-01T04:26:45.568Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 411 | 248 | 248 |
| range | collecting (descriptive) | 411 | 230 | 223 |
| state | collecting (descriptive) | 1643 | 547 | 545 |
| paired | collecting (descriptive) | 6570 | 4457 | 4452 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.418709 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00483488 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00120054 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00230234 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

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
| control | 73.99% | 0.0432926 |
| calibrated | 75.78% | 0.0494772 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4452 | 2426 | 2026 | 48.68% |
| 60m | perp_synchronized_clock | 4452 | 2426 | 2026 | 48.68% |
| 60m | combined_synchronized_clock | 4452 | 2366 | 2086 | 49.20% |
| 15m | perp_original_clock | 4452 | 2426 | 2026 | 47.94% |
| 15m | perp_synchronized_clock | 4452 | 2426 | 2026 | 47.94% |
| 15m | combined_synchronized_clock | 4452 | 2366 | 2086 | 47.13% |

## Data usability pilots

- Options: 1642 captures; usable 7d RR25 in 1424, usable 30d RR25 in 717; 1261 valid hourly changes.
- Liquidations: 3272 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4451}`.
- Exchange stress: 3285/3285 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2233}`. Ratings: `{"low": 2233}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
