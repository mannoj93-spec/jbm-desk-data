# Market studies

Generated 2026-12-22T16:06:21.580Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 354 | 190 | 190 |
| range | collecting (descriptive) | 354 | 180 | 177 |
| state | collecting (descriptive) | 1415 | 421 | 421 |
| paired | collecting (descriptive) | 5657 | 3545 | 3540 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.120355 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00224223 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.94% | 15.57% | 37.23% | 18.38% | 53.2176 | 1073.14 |
| ordinary/B2_10 | -16.46% | 14.24% | 34.43% | 16.89% | 33.7881 | 857.11 |
| ordinary/VOL_05 | -15.20% | 15.97% | 30.18% | 15.94% | 5.90274 | 98.0562 |
| ordinary/VOL_10 | -15.86% | 16.46% | 33.00% | 16.57% | 3.94465 | 65.5761 |
| stressed/B2_05 | -18.55% | 15.58% | 37.23% | 18.94% | 53.2796 | 1777.51 |
| stressed/B2_10 | -16.85% | 14.22% | 34.44% | 17.24% | 33.8314 | 1305.5 |
| stressed/VOL_05 | -15.27% | 15.96% | 30.18% | 15.97% | 5.90628 | 178.068 |
| stressed/VOL_10 | -15.90% | 16.45% | 33.01% | 16.58% | 3.94978 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3540 | 1986 | 1554 | 48.39% |
| 60m | perp_synchronized_clock | 3540 | 1986 | 1554 | 48.39% |
| 60m | combined_synchronized_clock | 3540 | 1943 | 1597 | 48.89% |
| 15m | perp_original_clock | 3540 | 1986 | 1554 | 48.34% |
| 15m | perp_synchronized_clock | 3540 | 1986 | 1554 | 48.34% |
| 15m | combined_synchronized_clock | 3540 | 1943 | 1597 | 47.50% |

## Data usability pilots

- Options: 1413 captures; usable 7d RR25 in 1244, usable 30d RR25 in 556; 1123 valid hourly changes.
- Liquidations: 2589 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3539}`.
- Exchange stress: 2829/2829 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1777}`. Ratings: `{"low": 1777}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
