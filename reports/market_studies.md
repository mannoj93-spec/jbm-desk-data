# Market studies

Generated 2026-12-22T20:27:09.680Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 355 | 192 | 192 |
| range | collecting (descriptive) | 355 | 182 | 177 |
| state | collecting (descriptive) | 1419 | 421 | 421 |
| paired | collecting (descriptive) | 5674 | 3562 | 3557 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.116431 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00228423 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.89% | 15.50% | 37.15% | 18.38% | 52.9806 | 1073.14 |
| ordinary/B2_10 | -16.42% | 14.18% | 34.34% | 16.89% | 33.6321 | 857.11 |
| ordinary/VOL_05 | -15.16% | 15.89% | 30.12% | 15.94% | 5.87547 | 98.0562 |
| ordinary/VOL_10 | -15.81% | 16.38% | 32.94% | 16.57% | 3.92682 | 65.5761 |
| stressed/B2_05 | -18.50% | 15.51% | 37.15% | 18.94% | 53.0436 | 1777.51 |
| stressed/B2_10 | -16.82% | 14.15% | 34.34% | 17.24% | 33.6757 | 1305.5 |
| stressed/VOL_05 | -15.23% | 15.89% | 30.12% | 15.97% | 5.879 | 178.068 |
| stressed/VOL_10 | -15.85% | 16.37% | 32.95% | 16.58% | 3.93192 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3557 | 1995 | 1562 | 48.52% |
| 60m | perp_synchronized_clock | 3557 | 1995 | 1562 | 48.52% |
| 60m | combined_synchronized_clock | 3557 | 1953 | 1604 | 49.05% |
| 15m | perp_original_clock | 3557 | 1995 | 1562 | 48.32% |
| 15m | perp_synchronized_clock | 3557 | 1995 | 1562 | 48.32% |
| 15m | combined_synchronized_clock | 3557 | 1953 | 1604 | 47.47% |

## Data usability pilots

- Options: 1418 captures; usable 7d RR25 in 1247, usable 30d RR25 in 561; 1124 valid hourly changes.
- Liquidations: 2600 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3555}`.
- Exchange stress: 2837/2837 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1785}`. Ratings: `{"low": 1785}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
