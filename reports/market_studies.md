# Market studies

Generated 2026-11-30T12:48:04.959Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 221 | 184 | 184 |
| range | collecting (descriptive) | 221 | 175 | 169 |
| state | collecting (descriptive) | 883 | 416 | 416 |
| paired | collecting (descriptive) | 3532 | 3434 | 3429 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.302757 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00473175 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00193611 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00187737 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.38% | 15.61% | 43.59% | 13.92% | 84.4564 | 1068.07 |
| ordinary/B2_10 | -11.96% | 14.31% | 42.23% | 13.13% | 53.9542 | 857.11 |
| ordinary/VOL_05 | -10.16% | 16.07% | 34.13% | 11.99% | 9.42665 | 98.0562 |
| ordinary/VOL_10 | -9.91% | 16.50% | 36.14% | 11.91% | 6.29857 | 65.5761 |
| stressed/B2_05 | -13.03% | 15.61% | 43.59% | 14.39% | 84.5492 | 1768.35 |
| stressed/B2_10 | -12.38% | 14.29% | 42.24% | 13.45% | 54.0211 | 1305.5 |
| stressed/VOL_05 | -10.23% | 16.06% | 34.14% | 12.02% | 9.43226 | 178.068 |
| stressed/VOL_10 | -9.96% | 16.50% | 36.15% | 11.93% | 6.30675 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.60% | 0.0400141 |
| calibrated | 73.96% | 0.0455811 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3429 | 1929 | 1500 | 48.57% |
| 60m | perp_synchronized_clock | 3429 | 1929 | 1500 | 48.57% |
| 60m | combined_synchronized_clock | 3429 | 1886 | 1543 | 48.94% |
| 15m | perp_original_clock | 3429 | 1929 | 1500 | 48.32% |
| 15m | perp_synchronized_clock | 3429 | 1929 | 1500 | 48.32% |
| 15m | combined_synchronized_clock | 3429 | 1886 | 1543 | 47.35% |

## Data usability pilots

- Options: 882 captures; usable 7d RR25 in 771, usable 30d RR25 in 413; 704 valid hourly changes.
- Liquidations: 2526 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3423}`.
- Exchange stress: 1766/1766 scheduled records. Capture states: `{"missed": 45, "ok": 1721}`. Ratings: `{"low": 1721}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
