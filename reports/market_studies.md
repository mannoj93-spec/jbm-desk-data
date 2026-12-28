# Market studies

Generated 2026-12-28T03:49:17.637Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 386 | 223 | 223 |
| range | collecting (descriptive) | 386 | 208 | 203 |
| state | collecting (descriptive) | 1546 | 490 | 488 |
| paired | collecting (descriptive) | 6184 | 4072 | 4066 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.207105 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00434409 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00124615 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00235182 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.32% | 15.66% | 36.29% | 18.38% | 53.9626 | 1153.95 |
| ordinary/B2_10 | -14.91% | 14.45% | 33.65% | 16.89% | 34.3863 | 923.702 |
| ordinary/VOL_05 | -13.82% | 15.62% | 29.36% | 15.94% | 5.46508 | 98.0562 |
| ordinary/VOL_10 | -14.23% | 16.37% | 32.26% | 16.57% | 3.65624 | 65.5761 |
| stressed/B2_05 | -17.02% | 15.66% | 36.30% | 18.94% | 54.029 | 1923.27 |
| stressed/B2_10 | -15.36% | 14.44% | 33.66% | 17.24% | 34.4295 | 1416.28 |
| stressed/VOL_05 | -13.89% | 15.62% | 29.36% | 15.97% | 5.46845 | 178.068 |
| stressed/VOL_10 | -14.28% | 16.37% | 32.27% | 16.58% | 3.66102 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.89% | 0.0423637 |
| calibrated | 75.37% | 0.0484487 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4066 | 2235 | 1831 | 48.37% |
| 60m | perp_synchronized_clock | 4066 | 2235 | 1831 | 48.37% |
| 60m | combined_synchronized_clock | 4066 | 2182 | 1884 | 48.90% |
| 15m | perp_original_clock | 4066 | 2235 | 1831 | 47.92% |
| 15m | perp_synchronized_clock | 4066 | 2235 | 1831 | 47.92% |
| 15m | combined_synchronized_clock | 4066 | 2182 | 1884 | 47.11% |

## Data usability pilots

- Options: 1545 captures; usable 7d RR25 in 1356, usable 30d RR25 in 665; 1213 valid hourly changes.
- Liquidations: 2981 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4063}`.
- Exchange stress: 3092/3092 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2040}`. Ratings: `{"low": 2040}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
