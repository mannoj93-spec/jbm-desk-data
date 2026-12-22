# Market studies

Generated 2026-12-22T05:33:31.018Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 351 | 188 | 188 |
| range | collecting (descriptive) | 351 | 179 | 177 |
| state | collecting (descriptive) | 1404 | 421 | 421 |
| paired | collecting (descriptive) | 5615 | 3503 | 3498 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.120052 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00216195 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.78% | 15.59% | 37.32% | 18.37% | 53.4599 | 1073.14 |
| ordinary/B2_10 | -16.33% | 14.27% | 34.53% | 16.89% | 33.9475 | 857.11 |
| ordinary/VOL_05 | -15.06% | 16.00% | 30.24% | 15.93% | 5.93063 | 98.0562 |
| ordinary/VOL_10 | -15.69% | 16.47% | 33.06% | 16.56% | 3.96289 | 65.5761 |
| stressed/B2_05 | -18.40% | 15.59% | 37.32% | 18.94% | 53.5207 | 1777.51 |
| stressed/B2_10 | -16.73% | 14.25% | 34.53% | 17.23% | 33.9906 | 1305.5 |
| stressed/VOL_05 | -15.13% | 16.00% | 30.24% | 15.96% | 5.93418 | 178.068 |
| stressed/VOL_10 | -15.74% | 16.47% | 33.06% | 16.58% | 3.96804 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3498 | 1964 | 1534 | 48.37% |
| 60m | perp_synchronized_clock | 3498 | 1964 | 1534 | 48.37% |
| 60m | combined_synchronized_clock | 3498 | 1919 | 1579 | 48.83% |
| 15m | perp_original_clock | 3498 | 1964 | 1534 | 48.17% |
| 15m | perp_synchronized_clock | 3498 | 1964 | 1534 | 48.17% |
| 15m | combined_synchronized_clock | 3498 | 1919 | 1579 | 47.32% |

## Data usability pilots

- Options: 1403 captures; usable 7d RR25 in 1234, usable 30d RR25 in 546; 1114 valid hourly changes.
- Liquidations: 2567 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3495}`.
- Exchange stress: 2808/2808 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1756}`. Ratings: `{"low": 1756}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
