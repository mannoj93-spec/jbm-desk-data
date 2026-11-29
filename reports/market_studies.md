# Market studies

Generated 2026-11-29T13:09:47.883Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 215 | 178 | 178 |
| range | collecting (descriptive) | 215 | 170 | 164 |
| state | collecting (descriptive) | 860 | 412 | 409 |
| paired | collecting (descriptive) | 3437 | 3339 | 3334 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.354302 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00423642 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00154165 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00191212 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.65% | 15.67% | 44.04% | 13.92% | 84.409 | 1045.52 |
| ordinary/B2_10 | -12.24% | 14.34% | 42.65% | 13.13% | 53.3308 | 836.707 |
| ordinary/VOL_05 | -10.29% | 16.21% | 34.41% | 11.99% | 9.67725 | 98.0562 |
| ordinary/VOL_10 | -10.07% | 16.61% | 36.35% | 11.91% | 6.46606 | 65.5761 |
| stressed/B2_05 | -13.28% | 15.68% | 44.05% | 14.39% | 84.5043 | 1727.65 |
| stressed/B2_10 | -12.64% | 14.32% | 42.65% | 13.45% | 53.4005 | 1268.57 |
| stressed/VOL_05 | -10.36% | 16.20% | 34.42% | 12.02% | 9.68297 | 178.068 |
| stressed/VOL_10 | -10.12% | 16.60% | 36.36% | 11.93% | 6.47445 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.73% | 0.0401444 |
| calibrated | 73.17% | 0.0452415 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3334 | 1882 | 1452 | 48.51% |
| 60m | perp_synchronized_clock | 3334 | 1882 | 1452 | 48.51% |
| 60m | combined_synchronized_clock | 3334 | 1844 | 1490 | 48.92% |
| 15m | perp_original_clock | 3334 | 1882 | 1452 | 48.46% |
| 15m | perp_synchronized_clock | 3334 | 1882 | 1452 | 48.46% |
| 15m | combined_synchronized_clock | 3334 | 1844 | 1490 | 47.45% |

## Data usability pilots

- Options: 858 captures; usable 7d RR25 in 747, usable 30d RR25 in 413; 680 valid hourly changes.
- Liquidations: 2457 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3331}`.
- Exchange stress: 1719/1719 scheduled records. Capture states: `{"missed": 45, "ok": 1674}`. Ratings: `{"low": 1674}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
