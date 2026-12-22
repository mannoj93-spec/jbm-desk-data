# Market studies

Generated 2026-12-22T11:48:42.033Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 352 | 189 | 189 |
| range | collecting (descriptive) | 352 | 180 | 177 |
| state | collecting (descriptive) | 1410 | 421 | 421 |
| paired | collecting (descriptive) | 5640 | 3528 | 3523 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.134042 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00225305 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -18.11% | 15.59% | 37.27% | 18.38% | 53.339 | 1073.14 |
| ordinary/B2_10 | -16.60% | 14.26% | 34.48% | 16.89% | 33.868 | 857.11 |
| ordinary/VOL_05 | -15.35% | 15.99% | 30.21% | 15.94% | 5.91671 | 98.0562 |
| ordinary/VOL_10 | -16.04% | 16.48% | 33.03% | 16.57% | 3.95378 | 65.5761 |
| stressed/B2_05 | -18.72% | 15.59% | 37.28% | 18.94% | 53.4003 | 1777.51 |
| stressed/B2_10 | -16.99% | 14.24% | 34.49% | 17.24% | 33.9112 | 1305.5 |
| stressed/VOL_05 | -15.42% | 15.99% | 30.21% | 15.97% | 5.92025 | 178.068 |
| stressed/VOL_10 | -16.09% | 16.47% | 33.04% | 16.58% | 3.95892 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3523 | 1977 | 1546 | 48.36% |
| 60m | perp_synchronized_clock | 3523 | 1977 | 1546 | 48.36% |
| 60m | combined_synchronized_clock | 3523 | 1934 | 1589 | 48.86% |
| 15m | perp_original_clock | 3523 | 1977 | 1546 | 48.31% |
| 15m | perp_synchronized_clock | 3523 | 1977 | 1546 | 48.31% |
| 15m | combined_synchronized_clock | 3523 | 1934 | 1589 | 47.47% |

## Data usability pilots

- Options: 1409 captures; usable 7d RR25 in 1240, usable 30d RR25 in 552; 1119 valid hourly changes.
- Liquidations: 2579 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3519}`.
- Exchange stress: 2820/2820 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1768}`. Ratings: `{"low": 1768}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
