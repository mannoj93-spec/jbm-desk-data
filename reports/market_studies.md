# Market studies

Generated 2026-12-23T06:33:47.981Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 357 | 194 | 194 |
| range | collecting (descriptive) | 357 | 184 | 179 |
| state | collecting (descriptive) | 1429 | 428 | 423 |
| paired | collecting (descriptive) | 5715 | 3603 | 3598 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.00988772 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00429713 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00222079 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00243191 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.18% | 15.87% | 37.04% | 18.38% | 53.2926 | 1082.26 |
| ordinary/B2_10 | -15.92% | 14.43% | 34.24% | 16.89% | 33.474 | 857.11 |
| ordinary/VOL_05 | -14.60% | 16.16% | 30.06% | 15.94% | 5.8478 | 98.0562 |
| ordinary/VOL_10 | -15.15% | 16.77% | 32.89% | 16.57% | 3.90867 | 65.5761 |
| stressed/B2_05 | -17.80% | 15.87% | 37.04% | 18.94% | 53.3548 | 1793.96 |
| stressed/B2_10 | -16.32% | 14.41% | 34.25% | 17.24% | 33.5178 | 1305.5 |
| stressed/VOL_05 | -14.67% | 16.15% | 30.06% | 15.97% | 5.85131 | 178.068 |
| stressed/VOL_10 | -15.20% | 16.76% | 32.90% | 16.58% | 3.91375 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.07% | 0.0407832 |
| calibrated | 74.30% | 0.0468962 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3598 | 2008 | 1590 | 48.56% |
| 60m | perp_synchronized_clock | 3598 | 2008 | 1590 | 48.56% |
| 60m | combined_synchronized_clock | 3598 | 1964 | 1634 | 49.13% |
| 15m | perp_original_clock | 3598 | 2008 | 1590 | 48.31% |
| 15m | perp_synchronized_clock | 3598 | 2008 | 1590 | 48.31% |
| 15m | combined_synchronized_clock | 3598 | 1964 | 1634 | 47.45% |

## Data usability pilots

- Options: 1428 captures; usable 7d RR25 in 1255, usable 30d RR25 in 571; 1129 valid hourly changes.
- Liquidations: 2630 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3595}`.
- Exchange stress: 2858/2858 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1806}`. Ratings: `{"low": 1806}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
