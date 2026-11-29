# Market studies

Generated 2026-11-29T11:47:55.315Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 214 | 177 | 177 |
| range | collecting (descriptive) | 214 | 169 | 163 |
| state | collecting (descriptive) | 858 | 411 | 409 |
| paired | collecting (descriptive) | 3432 | 3334 | 3328 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.362537 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00413371 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00154165 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00182166 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.84% | 15.69% | 44.04% | 13.92% | 84.7738 | 1045.52 |
| ordinary/B2_10 | -12.41% | 14.35% | 42.65% | 13.13% | 53.5627 | 836.707 |
| ordinary/VOL_05 | -10.39% | 16.24% | 34.46% | 11.99% | 9.71978 | 98.0562 |
| ordinary/VOL_10 | -10.18% | 16.65% | 36.39% | 11.91% | 6.49445 | 65.5761 |
| stressed/B2_05 | -13.47% | 15.69% | 44.04% | 14.39% | 84.8683 | 1727.65 |
| stressed/B2_10 | -12.81% | 14.33% | 42.66% | 13.45% | 53.6323 | 1268.57 |
| stressed/VOL_05 | -10.46% | 16.24% | 34.47% | 12.02% | 9.72552 | 178.068 |
| stressed/VOL_10 | -10.24% | 16.64% | 36.40% | 11.93% | 6.50288 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.55% | 0.0401834 |
| calibrated | 73.01% | 0.0451831 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3328 | 1878 | 1450 | 48.51% |
| 60m | perp_synchronized_clock | 3328 | 1878 | 1450 | 48.51% |
| 60m | combined_synchronized_clock | 3328 | 1841 | 1487 | 48.89% |
| 15m | perp_original_clock | 3328 | 1878 | 1450 | 48.51% |
| 15m | perp_synchronized_clock | 3328 | 1878 | 1450 | 48.51% |
| 15m | combined_synchronized_clock | 3328 | 1841 | 1487 | 47.47% |

## Data usability pilots

- Options: 857 captures; usable 7d RR25 in 746, usable 30d RR25 in 413; 679 valid hourly changes.
- Liquidations: 2451 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3323}`.
- Exchange stress: 1716/1716 scheduled records. Capture states: `{"missed": 45, "ok": 1671}`. Ratings: `{"low": 1671}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
