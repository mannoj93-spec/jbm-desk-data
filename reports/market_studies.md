# Market studies

Generated 2026-12-27T08:27:03.781Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 382 | 219 | 219 |
| range | collecting (descriptive) | 382 | 204 | 200 |
| state | collecting (descriptive) | 1527 | 479 | 477 |
| paired | collecting (descriptive) | 6106 | 3994 | 3989 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.209832 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00430191 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00133259 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00258523 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.05% | 15.68% | 36.32% | 18.38% | 54.1522 | 1148.75 |
| ordinary/B2_10 | -14.63% | 14.46% | 33.68% | 16.89% | 34.7054 | 923.702 |
| ordinary/VOL_05 | -13.63% | 15.72% | 29.44% | 15.94% | 5.51552 | 98.0562 |
| ordinary/VOL_10 | -14.01% | 16.46% | 32.34% | 16.57% | 3.68962 | 65.5761 |
| stressed/B2_05 | -16.74% | 15.68% | 36.33% | 18.94% | 54.2173 | 1913.88 |
| stressed/B2_10 | -15.08% | 14.45% | 33.69% | 17.24% | 34.748 | 1416.28 |
| stressed/VOL_05 | -13.70% | 15.71% | 29.45% | 15.97% | 5.51891 | 178.068 |
| stressed/VOL_10 | -14.06% | 16.45% | 32.35% | 16.58% | 3.69443 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.50% | 0.0424127 |
| calibrated | 75.00% | 0.0484817 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3989 | 2198 | 1791 | 48.27% |
| 60m | perp_synchronized_clock | 3989 | 2198 | 1791 | 48.27% |
| 60m | combined_synchronized_clock | 3989 | 2149 | 1840 | 48.91% |
| 15m | perp_original_clock | 3989 | 2198 | 1791 | 47.91% |
| 15m | perp_synchronized_clock | 3989 | 2198 | 1791 | 47.91% |
| 15m | combined_synchronized_clock | 3989 | 2149 | 1840 | 47.09% |

## Data usability pilots

- Options: 1526 captures; usable 7d RR25 in 1337, usable 30d RR25 in 646; 1196 valid hourly changes.
- Liquidations: 2924 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3987}`.
- Exchange stress: 3053/3053 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2001}`. Ratings: `{"low": 2001}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
