# Market studies

Generated 2026-12-25T10:34:10.638Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 370 | 207 | 207 |
| range | collecting (descriptive) | 370 | 195 | 190 |
| state | collecting (descriptive) | 1481 | 457 | 456 |
| paired | collecting (descriptive) | 5923 | 3811 | 3806 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.266281 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00408595 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00119312 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00285733 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.17% | 15.89% | 36.48% | 18.38% | 53.2768 | 1108.45 |
| ordinary/B2_10 | -14.58% | 14.59% | 33.80% | 16.89% | 33.7008 | 878.107 |
| ordinary/VOL_05 | -13.64% | 16.02% | 29.72% | 15.94% | 5.67194 | 98.0562 |
| ordinary/VOL_10 | -14.02% | 16.73% | 32.59% | 16.57% | 3.79296 | 65.5761 |
| stressed/B2_05 | -16.83% | 15.89% | 36.49% | 18.94% | 53.342 | 1841.21 |
| stressed/B2_10 | -15.00% | 14.58% | 33.80% | 17.24% | 33.7445 | 1343.5 |
| stressed/VOL_05 | -13.71% | 16.01% | 29.72% | 15.97% | 5.67539 | 178.068 |
| stressed/VOL_10 | -14.07% | 16.73% | 32.59% | 16.58% | 3.7979 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.11% | 0.0421596 |
| calibrated | 74.21% | 0.0481707 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3806 | 2096 | 1710 | 48.14% |
| 60m | perp_synchronized_clock | 3806 | 2096 | 1710 | 48.14% |
| 60m | combined_synchronized_clock | 3806 | 2050 | 1756 | 48.88% |
| 15m | perp_original_clock | 3806 | 2096 | 1710 | 47.81% |
| 15m | perp_synchronized_clock | 3806 | 2096 | 1710 | 47.81% |
| 15m | combined_synchronized_clock | 3806 | 2050 | 1756 | 47.07% |

## Data usability pilots

- Options: 1480 captures; usable 7d RR25 in 1291, usable 30d RR25 in 605; 1161 valid hourly changes.
- Liquidations: 2786 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3803}`.
- Exchange stress: 2962/2962 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1910}`. Ratings: `{"low": 1910}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
