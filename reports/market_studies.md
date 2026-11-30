# Market studies

Generated 2026-11-30T00:20:56.756Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 218 | 181 | 181 |
| range | collecting (descriptive) | 218 | 173 | 166 |
| state | collecting (descriptive) | 871 | 415 | 414 |
| paired | collecting (descriptive) | 3482 | 3384 | 3379 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.289791 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00443813 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00189368 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00177567 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.13% | 15.72% | 43.89% | 13.92% | 84.5182 | 1057.64 |
| ordinary/B2_10 | -11.71% | 14.41% | 42.51% | 13.13% | 53.6199 | 846.63 |
| ordinary/VOL_05 | -9.88% | 16.17% | 34.27% | 11.99% | 9.55045 | 98.0562 |
| ordinary/VOL_10 | -9.59% | 16.60% | 36.24% | 11.91% | 6.38132 | 65.5761 |
| stressed/B2_05 | -12.77% | 15.72% | 43.89% | 14.39% | 84.6119 | 1749.53 |
| stressed/B2_10 | -12.12% | 14.38% | 42.52% | 13.45% | 53.6885 | 1286.54 |
| stressed/VOL_05 | -9.96% | 16.16% | 34.27% | 12.02% | 9.55612 | 178.068 |
| stressed/VOL_10 | -9.64% | 16.59% | 36.25% | 11.93% | 6.3896 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.08% | 0.0400706 |
| calibrated | 73.49% | 0.0453591 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3379 | 1903 | 1476 | 48.61% |
| 60m | perp_synchronized_clock | 3379 | 1903 | 1476 | 48.61% |
| 60m | combined_synchronized_clock | 3379 | 1863 | 1516 | 48.95% |
| 15m | perp_original_clock | 3379 | 1903 | 1476 | 48.45% |
| 15m | perp_synchronized_clock | 3379 | 1903 | 1476 | 48.45% |
| 15m | combined_synchronized_clock | 3379 | 1863 | 1516 | 47.45% |

## Data usability pilots

- Options: 870 captures; usable 7d RR25 in 759, usable 30d RR25 in 413; 692 valid hourly changes.
- Liquidations: 2490 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3375}`.
- Exchange stress: 1741/1741 scheduled records. Capture states: `{"missed": 45, "ok": 1696}`. Ratings: `{"low": 1696}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
