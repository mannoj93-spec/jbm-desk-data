# Market studies

Generated 2026-12-25T04:04:21.454Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 369 | 205 | 205 |
| range | collecting (descriptive) | 369 | 194 | 188 |
| state | collecting (descriptive) | 1475 | 455 | 452 |
| paired | collecting (descriptive) | 5897 | 3785 | 3780 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.255061 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00405639 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00131881 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00277778 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.33% | 15.95% | 36.58% | 18.38% | 53.5229 | 1108.45 |
| ordinary/B2_10 | -14.74% | 14.65% | 33.87% | 16.89% | 33.8617 | 878.107 |
| ordinary/VOL_05 | -13.82% | 16.08% | 29.77% | 15.94% | 5.69882 | 98.0562 |
| ordinary/VOL_10 | -14.23% | 16.79% | 32.63% | 16.57% | 3.8107 | 65.5761 |
| stressed/B2_05 | -16.98% | 15.95% | 36.58% | 18.94% | 53.587 | 1841.21 |
| stressed/B2_10 | -15.16% | 14.63% | 33.88% | 17.24% | 33.9051 | 1343.5 |
| stressed/VOL_05 | -13.89% | 16.08% | 29.77% | 15.97% | 5.70228 | 178.068 |
| stressed/VOL_10 | -14.28% | 16.79% | 32.64% | 16.58% | 3.81567 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.81% | 0.042027 |
| calibrated | 73.94% | 0.0480291 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3780 | 2088 | 1692 | 48.23% |
| 60m | perp_synchronized_clock | 3780 | 2088 | 1692 | 48.23% |
| 60m | combined_synchronized_clock | 3780 | 2040 | 1740 | 48.92% |
| 15m | perp_original_clock | 3780 | 2088 | 1692 | 47.84% |
| 15m | perp_synchronized_clock | 3780 | 2088 | 1692 | 47.84% |
| 15m | combined_synchronized_clock | 3780 | 2040 | 1740 | 47.11% |

## Data usability pilots

- Options: 1473 captures; usable 7d RR25 in 1284, usable 30d RR25 in 605; 1154 valid hourly changes.
- Liquidations: 2768 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3779}`.
- Exchange stress: 2949/2949 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1897}`. Ratings: `{"low": 1897}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
