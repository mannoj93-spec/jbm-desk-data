# Market studies

Generated 2026-11-30T11:18:10.886Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 220 | 183 | 183 |
| range | collecting (descriptive) | 220 | 174 | 169 |
| state | collecting (descriptive) | 882 | 416 | 416 |
| paired | collecting (descriptive) | 3526 | 3428 | 3423 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.297054 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00473175 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00193611 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00188066 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.29% | 15.65% | 43.69% | 13.92% | 84.8176 | 1068.07 |
| ordinary/B2_10 | -11.87% | 14.35% | 42.32% | 13.13% | 54.1863 | 857.11 |
| ordinary/VOL_05 | -10.05% | 16.11% | 34.18% | 11.99% | 9.4675 | 98.0562 |
| ordinary/VOL_10 | -9.78% | 16.54% | 36.17% | 11.91% | 6.32587 | 65.5761 |
| stressed/B2_05 | -12.94% | 15.65% | 43.69% | 14.39% | 84.9097 | 1768.35 |
| stressed/B2_10 | -12.28% | 14.33% | 42.33% | 13.45% | 54.253 | 1305.5 |
| stressed/VOL_05 | -10.12% | 16.10% | 34.18% | 12.02% | 9.47313 | 178.068 |
| stressed/VOL_10 | -9.83% | 16.54% | 36.18% | 11.93% | 6.33408 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.60% | 0.0400141 |
| calibrated | 73.96% | 0.0455811 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3423 | 1926 | 1497 | 48.65% |
| 60m | perp_synchronized_clock | 3423 | 1926 | 1497 | 48.65% |
| 60m | combined_synchronized_clock | 3423 | 1883 | 1540 | 49.02% |
| 15m | perp_original_clock | 3423 | 1926 | 1497 | 48.29% |
| 15m | perp_synchronized_clock | 3423 | 1926 | 1497 | 48.29% |
| 15m | combined_synchronized_clock | 3423 | 1883 | 1540 | 47.32% |

## Data usability pilots

- Options: 881 captures; usable 7d RR25 in 770, usable 30d RR25 in 413; 703 valid hourly changes.
- Liquidations: 2523 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3419}`.
- Exchange stress: 1763/1763 scheduled records. Capture states: `{"missed": 45, "ok": 1718}`. Ratings: `{"low": 1718}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
