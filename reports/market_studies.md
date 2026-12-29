# Market studies

Generated 2026-12-29T11:51:51.227Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 394 | 231 | 231 |
| range | collecting (descriptive) | 394 | 214 | 210 |
| state | collecting (descriptive) | 1578 | 510 | 506 |
| paired | collecting (descriptive) | 6312 | 4199 | 4194 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.23335 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00456939 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00115955 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00223534 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.61% | 15.49% | 36.02% | 18.38% | 53.7662 | 1167.35 |
| ordinary/B2_10 | -15.23% | 14.39% | 33.59% | 16.89% | 33.7705 | 923.702 |
| ordinary/VOL_05 | -14.04% | 15.43% | 29.18% | 15.94% | 5.36726 | 98.0562 |
| ordinary/VOL_10 | -14.49% | 16.20% | 32.10% | 16.57% | 3.5916 | 65.5761 |
| stressed/B2_05 | -17.31% | 15.49% | 36.02% | 18.94% | 53.8343 | 1947.43 |
| stressed/B2_10 | -15.67% | 14.38% | 33.59% | 17.24% | 33.8147 | 1416.28 |
| stressed/VOL_05 | -14.11% | 15.43% | 29.18% | 15.97% | 5.37059 | 178.068 |
| stressed/VOL_10 | -14.54% | 16.20% | 32.11% | 16.58% | 3.59629 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.29% | 0.0427066 |
| calibrated | 75.71% | 0.0488232 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4194 | 2299 | 1895 | 48.41% |
| 60m | perp_synchronized_clock | 4194 | 2299 | 1895 | 48.41% |
| 60m | combined_synchronized_clock | 4194 | 2245 | 1949 | 48.91% |
| 15m | perp_original_clock | 4194 | 2299 | 1895 | 47.85% |
| 15m | perp_synchronized_clock | 4194 | 2299 | 1895 | 47.85% |
| 15m | combined_synchronized_clock | 4194 | 2245 | 1949 | 47.08% |

## Data usability pilots

- Options: 1577 captures; usable 7d RR25 in 1388, usable 30d RR25 in 697; 1235 valid hourly changes.
- Liquidations: 3077 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4191}`.
- Exchange stress: 3156/3156 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2104}`. Ratings: `{"low": 2104}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
