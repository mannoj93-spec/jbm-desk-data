# Market studies

Generated 2026-12-29T00:25:56.242Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 392 | 229 | 229 |
| range | collecting (descriptive) | 392 | 212 | 207 |
| state | collecting (descriptive) | 1567 | 504 | 501 |
| paired | collecting (descriptive) | 6266 | 4153 | 4148 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.22945 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00439842 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.0012118 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00222999 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.43% | 15.53% | 36.07% | 18.38% | 53.7381 | 1162.64 |
| ordinary/B2_10 | -15.05% | 14.41% | 33.60% | 16.89% | 33.9225 | 923.702 |
| ordinary/VOL_05 | -13.92% | 15.48% | 29.22% | 15.94% | 5.39138 | 98.0562 |
| ordinary/VOL_10 | -14.34% | 16.25% | 32.14% | 16.57% | 3.60755 | 65.5761 |
| stressed/B2_05 | -17.13% | 15.53% | 36.08% | 18.94% | 53.806 | 1938.92 |
| stressed/B2_10 | -15.49% | 14.40% | 33.61% | 17.24% | 33.9666 | 1416.28 |
| stressed/VOL_05 | -13.99% | 15.48% | 29.22% | 15.97% | 5.39472 | 178.068 |
| stressed/VOL_10 | -14.39% | 16.24% | 32.15% | 16.58% | 3.61226 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.40% | 0.0424674 |
| calibrated | 75.85% | 0.0485731 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4148 | 2277 | 1871 | 48.31% |
| 60m | perp_synchronized_clock | 4148 | 2277 | 1871 | 48.31% |
| 60m | combined_synchronized_clock | 4148 | 2225 | 1923 | 48.81% |
| 15m | perp_original_clock | 4148 | 2277 | 1871 | 47.83% |
| 15m | perp_synchronized_clock | 4148 | 2277 | 1871 | 47.83% |
| 15m | combined_synchronized_clock | 4148 | 2225 | 1923 | 47.01% |

## Data usability pilots

- Options: 1566 captures; usable 7d RR25 in 1377, usable 30d RR25 in 686; 1231 valid hourly changes.
- Liquidations: 3044 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4147}`.
- Exchange stress: 3133/3133 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2081}`. Ratings: `{"low": 2081}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
