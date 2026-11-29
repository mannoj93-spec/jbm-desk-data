# Market studies

Generated 2026-11-29T19:48:07.740Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 216 | 179 | 179 |
| range | collecting (descriptive) | 216 | 171 | 165 |
| state | collecting (descriptive) | 866 | 414 | 412 |
| paired | collecting (descriptive) | 3464 | 3366 | 3361 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.294028 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00433789 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00183483 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00184097 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.15% | 15.79% | 43.99% | 13.92% | 85.2545 | 1057.64 |
| ordinary/B2_10 | -11.73% | 14.47% | 42.60% | 13.13% | 54.0897 | 846.63 |
| ordinary/VOL_05 | -9.90% | 16.25% | 34.36% | 11.99% | 9.63475 | 98.0562 |
| ordinary/VOL_10 | -9.61% | 16.68% | 36.32% | 11.91% | 6.43768 | 65.5761 |
| stressed/B2_05 | -12.79% | 15.79% | 43.99% | 14.39% | 85.3465 | 1749.53 |
| stressed/B2_10 | -12.14% | 14.45% | 42.61% | 13.45% | 54.1581 | 1286.54 |
| stressed/VOL_05 | -9.97% | 16.24% | 34.37% | 12.02% | 9.64046 | 178.068 |
| stressed/VOL_10 | -9.66% | 16.67% | 36.32% | 11.93% | 6.44603 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.91% | 0.0401035 |
| calibrated | 73.33% | 0.0452968 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3361 | 1896 | 1465 | 48.58% |
| 60m | perp_synchronized_clock | 3361 | 1896 | 1465 | 48.58% |
| 60m | combined_synchronized_clock | 3361 | 1857 | 1504 | 48.95% |
| 15m | perp_original_clock | 3361 | 1896 | 1465 | 48.52% |
| 15m | perp_synchronized_clock | 3361 | 1896 | 1465 | 48.52% |
| 15m | combined_synchronized_clock | 3361 | 1857 | 1504 | 47.50% |

## Data usability pilots

- Options: 865 captures; usable 7d RR25 in 754, usable 30d RR25 in 413; 687 valid hourly changes.
- Liquidations: 2475 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3355}`.
- Exchange stress: 1732/1732 scheduled records. Capture states: `{"missed": 45, "ok": 1687}`. Ratings: `{"low": 1687}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
