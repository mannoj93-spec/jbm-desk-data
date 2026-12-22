# Market studies

Generated 2026-12-22T19:33:42.942Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 354 | 191 | 191 |
| range | collecting (descriptive) | 354 | 181 | 177 |
| state | collecting (descriptive) | 1418 | 421 | 421 |
| paired | collecting (descriptive) | 5671 | 3559 | 3554 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.123113 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00228616 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.98% | 15.53% | 37.19% | 18.38% | 53.0998 | 1073.14 |
| ordinary/B2_10 | -16.49% | 14.20% | 34.38% | 16.89% | 33.7106 | 857.11 |
| ordinary/VOL_05 | -15.24% | 15.93% | 30.15% | 15.94% | 5.88919 | 98.0562 |
| ordinary/VOL_10 | -15.90% | 16.41% | 32.97% | 16.57% | 3.93579 | 65.5761 |
| stressed/B2_05 | -18.59% | 15.54% | 37.19% | 18.94% | 53.1623 | 1777.51 |
| stressed/B2_10 | -16.89% | 14.18% | 34.39% | 17.24% | 33.754 | 1305.5 |
| stressed/VOL_05 | -15.31% | 15.92% | 30.15% | 15.97% | 5.89272 | 178.068 |
| stressed/VOL_10 | -15.95% | 16.41% | 32.98% | 16.58% | 3.94091 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3554 | 1992 | 1562 | 48.44% |
| 60m | perp_synchronized_clock | 3554 | 1992 | 1562 | 48.44% |
| 60m | combined_synchronized_clock | 3554 | 1950 | 1604 | 48.97% |
| 15m | perp_original_clock | 3554 | 1992 | 1562 | 48.29% |
| 15m | perp_synchronized_clock | 3554 | 1992 | 1562 | 48.29% |
| 15m | combined_synchronized_clock | 3554 | 1950 | 1604 | 47.44% |

## Data usability pilots

- Options: 1417 captures; usable 7d RR25 in 1246, usable 30d RR25 in 560; 1123 valid hourly changes.
- Liquidations: 2597 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3551}`.
- Exchange stress: 2836/2836 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1784}`. Ratings: `{"low": 1784}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
