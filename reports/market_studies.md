# Market studies

Generated 2026-12-26T06:04:14.933Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 375 | 212 | 212 |
| range | collecting (descriptive) | 375 | 200 | 195 |
| state | collecting (descriptive) | 1501 | 466 | 464 |
| paired | collecting (descriptive) | 6001 | 3889 | 3884 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.210466 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00422569 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00153165 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00267122 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.57% | 15.87% | 36.31% | 18.38% | 53.2407 | 1118.23 |
| ordinary/B2_10 | -15.12% | 14.63% | 33.65% | 16.89% | 34.014 | 890.3 |
| ordinary/VOL_05 | -13.97% | 15.95% | 29.60% | 15.94% | 5.60583 | 98.0562 |
| ordinary/VOL_10 | -14.41% | 16.69% | 32.48% | 16.57% | 3.74928 | 65.5761 |
| stressed/B2_05 | -17.23% | 15.87% | 36.31% | 18.94% | 53.3074 | 1858.86 |
| stressed/B2_10 | -15.54% | 14.62% | 33.66% | 17.24% | 34.0577 | 1365.56 |
| stressed/VOL_05 | -14.04% | 15.94% | 29.61% | 15.97% | 5.60925 | 178.068 |
| stressed/VOL_10 | -14.45% | 16.69% | 32.49% | 16.58% | 3.75417 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.82% | 0.0426177 |
| calibrated | 74.36% | 0.0486558 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3884 | 2138 | 1746 | 48.18% |
| 60m | perp_synchronized_clock | 3884 | 2138 | 1746 | 48.18% |
| 60m | combined_synchronized_clock | 3884 | 2092 | 1792 | 48.85% |
| 15m | perp_original_clock | 3884 | 2138 | 1746 | 47.80% |
| 15m | perp_synchronized_clock | 3884 | 2138 | 1746 | 47.80% |
| 15m | combined_synchronized_clock | 3884 | 2092 | 1792 | 46.99% |

## Data usability pilots

- Options: 1499 captures; usable 7d RR25 in 1310, usable 30d RR25 in 619; 1178 valid hourly changes.
- Liquidations: 2846 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3883}`.
- Exchange stress: 3001/3001 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1949}`. Ratings: `{"low": 1949}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
