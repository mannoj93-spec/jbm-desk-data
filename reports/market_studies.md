# Market studies

Generated 2026-12-24T10:04:11.793Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 364 | 201 | 201 |
| range | collecting (descriptive) | 364 | 190 | 185 |
| state | collecting (descriptive) | 1457 | 446 | 443 |
| paired | collecting (descriptive) | 5825 | 3713 | 3708 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.0345252 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00407118 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00168822 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00288228 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.73% | 15.74% | 36.72% | 18.38% | 53.3777 | 1097.75 |
| ordinary/B2_10 | -15.45% | 14.33% | 33.97% | 16.89% | 33.5777 | 867.945 |
| ordinary/VOL_05 | -14.25% | 15.96% | 29.87% | 15.94% | 5.75279 | 98.0562 |
| ordinary/VOL_10 | -14.74% | 16.59% | 32.72% | 16.57% | 3.84627 | 65.5761 |
| stressed/B2_05 | -17.38% | 15.74% | 36.73% | 18.94% | 53.4418 | 1821.9 |
| stressed/B2_10 | -15.86% | 14.31% | 33.97% | 17.24% | 33.6218 | 1325.11 |
| stressed/VOL_05 | -14.32% | 15.96% | 29.87% | 15.97% | 5.75628 | 178.068 |
| stressed/VOL_10 | -14.79% | 16.59% | 32.73% | 16.58% | 3.85128 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.35% | 0.0416571 |
| calibrated | 73.51% | 0.0477055 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3708 | 2063 | 1645 | 48.28% |
| 60m | perp_synchronized_clock | 3708 | 2063 | 1645 | 48.28% |
| 60m | combined_synchronized_clock | 3708 | 2016 | 1692 | 49.01% |
| 15m | perp_original_clock | 3708 | 2063 | 1645 | 47.99% |
| 15m | perp_synchronized_clock | 3708 | 2063 | 1645 | 47.99% |
| 15m | combined_synchronized_clock | 3708 | 2016 | 1692 | 47.27% |

## Data usability pilots

- Options: 1455 captures; usable 7d RR25 in 1270, usable 30d RR25 in 598; 1143 valid hourly changes.
- Liquidations: 2714 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3707}`.
- Exchange stress: 2913/2913 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1861}`. Ratings: `{"low": 1861}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
