# Market studies

Generated 2026-12-31T13:04:29.405Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 407 | 244 | 244 |
| range | collecting (descriptive) | 407 | 226 | 220 |
| state | collecting (descriptive) | 1628 | 542 | 540 |
| paired | collecting (descriptive) | 6509 | 4396 | 4391 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.385364 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00479562 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00124136 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00229162 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.65% | 15.58% | 35.69% | 18.38% | 52.9272 | 1179.5 |
| ordinary/B2_10 | -14.12% | 14.66% | 33.41% | 16.89% | 33.3701 | 934.11 |
| ordinary/VOL_05 | -12.81% | 15.61% | 29.09% | 15.94% | 5.62587 | 105.785 |
| ordinary/VOL_10 | -13.51% | 16.18% | 31.86% | 16.57% | 3.49043 | 65.5761 |
| stressed/B2_05 | -16.37% | 15.58% | 35.70% | 18.94% | 52.9997 | 1969.33 |
| stressed/B2_10 | -14.58% | 14.65% | 33.41% | 17.24% | 33.4147 | 1435.1 |
| stressed/VOL_05 | -12.89% | 15.61% | 29.09% | 15.97% | 5.62941 | 192.112 |
| stressed/VOL_10 | -13.56% | 16.18% | 31.87% | 16.58% | 3.495 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.64% | 0.0431534 |
| calibrated | 75.45% | 0.0493171 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4391 | 2396 | 1995 | 48.62% |
| 60m | perp_synchronized_clock | 4391 | 2396 | 1995 | 48.62% |
| 60m | combined_synchronized_clock | 4391 | 2343 | 2048 | 49.17% |
| 15m | perp_original_clock | 4391 | 2396 | 1995 | 47.91% |
| 15m | perp_synchronized_clock | 4391 | 2396 | 1995 | 47.91% |
| 15m | combined_synchronized_clock | 4391 | 2343 | 2048 | 47.16% |

## Data usability pilots

- Options: 1626 captures; usable 7d RR25 in 1416, usable 30d RR25 in 717; 1256 valid hourly changes.
- Liquidations: 3227 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4391}`.
- Exchange stress: 3255/3255 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2203}`. Ratings: `{"low": 2203}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
