# Market studies

Generated 2026-12-26T16:59:46.843Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 378 | 215 | 215 |
| range | collecting (descriptive) | 378 | 202 | 196 |
| state | collecting (descriptive) | 1511 | 470 | 468 |
| paired | collecting (descriptive) | 6044 | 3932 | 3926 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.23043 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00424165 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00141372 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00280183 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.24% | 15.79% | 36.30% | 18.38% | 53.309 | 1125.61 |
| ordinary/B2_10 | -14.78% | 14.57% | 33.64% | 16.89% | 33.7781 | 890.3 |
| ordinary/VOL_05 | -13.75% | 15.85% | 29.53% | 15.94% | 5.56707 | 98.0562 |
| ordinary/VOL_10 | -14.15% | 16.59% | 32.42% | 16.57% | 3.72369 | 65.5761 |
| stressed/B2_05 | -16.91% | 15.79% | 36.30% | 18.94% | 53.3762 | 1872.17 |
| stressed/B2_10 | -15.21% | 14.56% | 33.65% | 17.24% | 33.8222 | 1365.56 |
| stressed/VOL_05 | -13.83% | 15.84% | 29.54% | 15.97% | 5.57048 | 178.068 |
| stressed/VOL_10 | -14.20% | 16.59% | 32.43% | 16.58% | 3.72855 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.96% | 0.0426213 |
| calibrated | 74.49% | 0.0486661 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3926 | 2159 | 1767 | 48.31% |
| 60m | perp_synchronized_clock | 3926 | 2159 | 1767 | 48.31% |
| 60m | combined_synchronized_clock | 3926 | 2111 | 1815 | 49.03% |
| 15m | perp_original_clock | 3926 | 2159 | 1767 | 47.89% |
| 15m | perp_synchronized_clock | 3926 | 2159 | 1767 | 47.89% |
| 15m | combined_synchronized_clock | 3926 | 2111 | 1815 | 47.04% |

## Data usability pilots

- Options: 1510 captures; usable 7d RR25 in 1321, usable 30d RR25 in 630; 1187 valid hourly changes.
- Liquidations: 2876 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3923}`.
- Exchange stress: 3022/3022 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1970}`. Ratings: `{"low": 1970}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
