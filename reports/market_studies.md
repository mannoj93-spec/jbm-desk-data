# Market studies

Generated 2026-11-29T20:22:20.844Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 217 | 180 | 180 |
| range | collecting (descriptive) | 217 | 172 | 165 |
| state | collecting (descriptive) | 867 | 414 | 412 |
| paired | collecting (descriptive) | 3466 | 3368 | 3363 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.283727 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00433789 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00183483 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00183988 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.03% | 15.76% | 43.94% | 13.92% | 84.8832 | 1057.64 |
| ordinary/B2_10 | -11.61% | 14.45% | 42.55% | 13.13% | 53.8528 | 846.63 |
| ordinary/VOL_05 | -9.81% | 16.21% | 34.32% | 11.99% | 9.59223 | 98.0562 |
| ordinary/VOL_10 | -9.50% | 16.64% | 36.28% | 11.91% | 6.40925 | 65.5761 |
| stressed/B2_05 | -12.67% | 15.76% | 43.94% | 14.39% | 84.976 | 1749.53 |
| stressed/B2_10 | -12.02% | 14.42% | 42.56% | 13.45% | 53.9213 | 1286.54 |
| stressed/VOL_05 | -9.88% | 16.21% | 34.32% | 12.02% | 9.59792 | 178.068 |
| stressed/VOL_10 | -9.55% | 16.64% | 36.29% | 11.93% | 6.41757 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.91% | 0.0401035 |
| calibrated | 73.33% | 0.0452968 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3363 | 1896 | 1467 | 48.58% |
| 60m | perp_synchronized_clock | 3363 | 1896 | 1467 | 48.58% |
| 60m | combined_synchronized_clock | 3363 | 1857 | 1506 | 48.95% |
| 15m | perp_original_clock | 3363 | 1896 | 1467 | 48.52% |
| 15m | perp_synchronized_clock | 3363 | 1896 | 1467 | 48.52% |
| 15m | combined_synchronized_clock | 3363 | 1857 | 1506 | 47.50% |

## Data usability pilots

- Options: 866 captures; usable 7d RR25 in 755, usable 30d RR25 in 413; 688 valid hourly changes.
- Liquidations: 2478 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3359}`.
- Exchange stress: 1733/1733 scheduled records. Capture states: `{"missed": 45, "ok": 1688}`. Ratings: `{"low": 1688}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
