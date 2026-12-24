# Market studies

Generated 2026-12-24T02:09:55.734Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 362 | 199 | 199 |
| range | collecting (descriptive) | 362 | 188 | 183 |
| state | collecting (descriptive) | 1449 | 441 | 439 |
| paired | collecting (descriptive) | 5793 | 3681 | 3676 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.00877277 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00394145 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00187056 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00282236 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.22% | 15.70% | 36.79% | 18.38% | 53.1171 | 1089.34 |
| ordinary/B2_10 | -15.93% | 14.27% | 34.02% | 16.89% | 33.0862 | 857.11 |
| ordinary/VOL_05 | -14.61% | 15.99% | 29.92% | 15.94% | 5.77988 | 98.0562 |
| ordinary/VOL_10 | -15.16% | 16.60% | 32.77% | 16.57% | 3.86407 | 65.5761 |
| stressed/B2_05 | -17.85% | 15.71% | 36.79% | 18.94% | 53.1812 | 1806.73 |
| stressed/B2_10 | -16.33% | 14.26% | 34.03% | 17.24% | 33.1305 | 1305.5 |
| stressed/VOL_05 | -14.68% | 15.98% | 29.93% | 15.97% | 5.78338 | 178.068 |
| stressed/VOL_10 | -15.21% | 16.59% | 32.78% | 16.58% | 3.8691 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.58% | 0.0413559 |
| calibrated | 73.77% | 0.0474361 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3676 | 2045 | 1631 | 48.31% |
| 60m | perp_synchronized_clock | 3676 | 2045 | 1631 | 48.31% |
| 60m | combined_synchronized_clock | 3676 | 1999 | 1677 | 49.02% |
| 15m | perp_original_clock | 3676 | 2045 | 1631 | 47.92% |
| 15m | perp_synchronized_clock | 3676 | 2045 | 1631 | 47.92% |
| 15m | combined_synchronized_clock | 3676 | 1999 | 1677 | 47.27% |

## Data usability pilots

- Options: 1447 captures; usable 7d RR25 in 1265, usable 30d RR25 in 590; 1139 valid hourly changes.
- Liquidations: 2690 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3675}`.
- Exchange stress: 2897/2897 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1845}`. Ratings: `{"low": 1845}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
