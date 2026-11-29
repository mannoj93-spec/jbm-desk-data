# Market studies

Generated 2026-11-29T01:09:11.629Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 212 | 175 | 175 |
| range | collecting (descriptive) | 212 | 167 | 161 |
| state | collecting (descriptive) | 848 | 408 | 407 |
| paired | collecting (descriptive) | 3389 | 3291 | 3286 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.358888 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00392446 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.0013506 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00186397 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.44% | 15.68% | 44.03% | 13.92% | 85.5249 | 1045.52 |
| ordinary/B2_10 | -12.04% | 14.34% | 42.64% | 13.13% | 54.0399 | 836.707 |
| ordinary/VOL_05 | -10.17% | 16.31% | 34.56% | 11.99% | 9.80709 | 98.0562 |
| ordinary/VOL_10 | -9.93% | 16.71% | 36.47% | 11.91% | 6.55278 | 65.5761 |
| stressed/B2_05 | -13.07% | 15.69% | 44.03% | 14.39% | 85.6176 | 1727.65 |
| stressed/B2_10 | -12.43% | 14.32% | 42.65% | 13.45% | 54.1093 | 1268.57 |
| stressed/VOL_05 | -10.25% | 16.31% | 34.56% | 12.02% | 9.81287 | 178.068 |
| stressed/VOL_10 | -9.98% | 16.70% | 36.48% | 11.93% | 6.56128 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.19% | 0.0403257 |
| calibrated | 72.67% | 0.0451269 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3286 | 1851 | 1435 | 48.57% |
| 60m | perp_synchronized_clock | 3286 | 1851 | 1435 | 48.57% |
| 60m | combined_synchronized_clock | 3286 | 1817 | 1469 | 48.98% |
| 15m | perp_original_clock | 3286 | 1851 | 1435 | 48.78% |
| 15m | perp_synchronized_clock | 3286 | 1851 | 1435 | 48.78% |
| 15m | combined_synchronized_clock | 3286 | 1817 | 1469 | 47.77% |

## Data usability pilots

- Options: 846 captures; usable 7d RR25 in 735, usable 30d RR25 in 413; 670 valid hourly changes.
- Liquidations: 2421 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3283}`.
- Exchange stress: 1695/1695 scheduled records. Capture states: `{"missed": 45, "ok": 1650}`. Ratings: `{"low": 1650}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
