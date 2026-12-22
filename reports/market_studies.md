# Market studies

Generated 2026-12-22T01:33:41.344Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 350 | 187 | 187 |
| range | collecting (descriptive) | 350 | 178 | 177 |
| state | collecting (descriptive) | 1400 | 421 | 421 |
| paired | collecting (descriptive) | 5599 | 3487 | 3482 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.149805 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00202829 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -18.10% | 15.55% | 37.36% | 18.37% | 53.5807 | 1073.14 |
| ordinary/B2_10 | -16.59% | 14.26% | 34.58% | 16.89% | 34.0272 | 857.11 |
| ordinary/VOL_05 | -15.35% | 15.99% | 30.27% | 15.93% | 5.94455 | 98.0562 |
| ordinary/VOL_10 | -16.04% | 16.44% | 33.09% | 16.56% | 3.97198 | 65.5761 |
| stressed/B2_05 | -18.72% | 15.56% | 37.36% | 18.94% | 53.6409 | 1777.51 |
| stressed/B2_10 | -16.99% | 14.23% | 34.58% | 17.23% | 34.0701 | 1305.5 |
| stressed/VOL_05 | -15.42% | 15.98% | 30.27% | 15.96% | 5.9481 | 178.068 |
| stressed/VOL_10 | -16.08% | 16.44% | 33.09% | 16.58% | 3.97714 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3482 | 1958 | 1524 | 48.47% |
| 60m | perp_synchronized_clock | 3482 | 1958 | 1524 | 48.47% |
| 60m | combined_synchronized_clock | 3482 | 1913 | 1569 | 48.88% |
| 15m | perp_original_clock | 3482 | 1958 | 1524 | 48.26% |
| 15m | perp_synchronized_clock | 3482 | 1958 | 1524 | 48.26% |
| 15m | combined_synchronized_clock | 3482 | 1913 | 1569 | 47.41% |

## Data usability pilots

- Options: 1399 captures; usable 7d RR25 in 1230, usable 30d RR25 in 542; 1110 valid hourly changes.
- Liquidations: 2563 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3479}`.
- Exchange stress: 2800/2800 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1748}`. Ratings: `{"low": 1748}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
