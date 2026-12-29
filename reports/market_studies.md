# Market studies

Generated 2026-12-29T12:34:02.600Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 395 | 232 | 232 |
| range | collecting (descriptive) | 395 | 214 | 210 |
| state | collecting (descriptive) | 1579 | 510 | 506 |
| paired | collecting (descriptive) | 6315 | 4202 | 4197 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.222252 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00456939 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00115955 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00223374 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.75% | 15.46% | 36.00% | 18.38% | 53.6531 | 1167.35 |
| ordinary/B2_10 | -15.39% | 14.37% | 33.58% | 16.89% | 33.6977 | 923.702 |
| ordinary/VOL_05 | -14.15% | 15.40% | 29.16% | 15.94% | 5.3557 | 98.0562 |
| ordinary/VOL_10 | -14.62% | 16.17% | 32.08% | 16.57% | 3.58396 | 65.5761 |
| stressed/B2_05 | -17.45% | 15.47% | 36.00% | 18.94% | 53.7219 | 1947.43 |
| stressed/B2_10 | -15.83% | 14.36% | 33.59% | 17.24% | 33.7421 | 1416.28 |
| stressed/VOL_05 | -14.22% | 15.40% | 29.16% | 15.97% | 5.35902 | 178.068 |
| stressed/VOL_10 | -14.67% | 16.17% | 32.09% | 16.58% | 3.58864 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.29% | 0.0427066 |
| calibrated | 75.71% | 0.0488232 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4197 | 2302 | 1895 | 48.39% |
| 60m | perp_synchronized_clock | 4197 | 2302 | 1895 | 48.39% |
| 60m | combined_synchronized_clock | 4197 | 2248 | 1949 | 48.89% |
| 15m | perp_original_clock | 4197 | 2302 | 1895 | 47.83% |
| 15m | perp_synchronized_clock | 4197 | 2302 | 1895 | 47.83% |
| 15m | combined_synchronized_clock | 4197 | 2248 | 1949 | 47.06% |

## Data usability pilots

- Options: 1578 captures; usable 7d RR25 in 1389, usable 30d RR25 in 698; 1236 valid hourly changes.
- Liquidations: 3080 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4195}`.
- Exchange stress: 3158/3158 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2106}`. Ratings: `{"low": 2106}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
