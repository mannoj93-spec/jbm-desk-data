# Market studies

Generated 2026-12-30T14:49:52.604Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 401 | 238 | 238 |
| range | collecting (descriptive) | 401 | 220 | 214 |
| state | collecting (descriptive) | 1605 | 526 | 524 |
| paired | collecting (descriptive) | 6420 | 4307 | 4302 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.245852 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00496032 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00123147 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00238261 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.57% | 15.32% | 35.86% | 18.38% | 52.9553 | 1167.35 |
| ordinary/B2_10 | -15.18% | 14.26% | 33.53% | 16.89% | 33.2493 | 923.702 |
| ordinary/VOL_05 | -13.93% | 15.26% | 29.09% | 15.94% | 5.70171 | 105.785 |
| ordinary/VOL_10 | -14.45% | 16.00% | 31.97% | 16.57% | 3.53681 | 65.5761 |
| stressed/B2_05 | -17.27% | 15.32% | 35.86% | 18.94% | 53.027 | 1947.43 |
| stressed/B2_10 | -15.62% | 14.25% | 33.54% | 17.24% | 33.2944 | 1416.28 |
| stressed/VOL_05 | -14.01% | 15.25% | 29.09% | 15.97% | 5.70527 | 192.112 |
| stressed/VOL_10 | -14.50% | 16.00% | 31.97% | 16.58% | 3.54143 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.83% | 0.0429411 |
| calibrated | 74.77% | 0.0490717 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4302 | 2348 | 1954 | 48.42% |
| 60m | perp_synchronized_clock | 4302 | 2348 | 1954 | 48.42% |
| 60m | combined_synchronized_clock | 4302 | 2296 | 2006 | 49.00% |
| 15m | perp_original_clock | 4302 | 2348 | 1954 | 47.83% |
| 15m | perp_synchronized_clock | 4302 | 2348 | 1954 | 47.83% |
| 15m | combined_synchronized_clock | 4302 | 2296 | 2006 | 47.13% |

## Data usability pilots

- Options: 1604 captures; usable 7d RR25 in 1409, usable 30d RR25 in 717; 1252 valid hourly changes.
- Liquidations: 3158 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4299}`.
- Exchange stress: 3210/3210 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2158}`. Ratings: `{"low": 2158}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
