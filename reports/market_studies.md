# Market studies

Generated 2026-12-22T00:05:03.880Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 350 | 186 | 186 |
| range | collecting (descriptive) | 350 | 177 | 177 |
| state | collecting (descriptive) | 1399 | 421 | 421 |
| paired | collecting (descriptive) | 5593 | 3481 | 3479 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.263028 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00532695 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00197614 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.86% | 15.59% | 43.44% | 13.92% | 84.235 | 1073.14 |
| ordinary/B2_10 | -12.35% | 14.28% | 42.05% | 13.13% | 53.4961 | 857.11 |
| ordinary/VOL_05 | -10.59% | 16.03% | 34.04% | 11.99% | 9.34603 | 98.0562 |
| ordinary/VOL_10 | -10.42% | 16.49% | 36.07% | 11.91% | 6.24472 | 65.5761 |
| stressed/B2_05 | -13.52% | 15.59% | 43.45% | 14.39% | 84.3284 | 1777.51 |
| stressed/B2_10 | -12.76% | 14.25% | 42.05% | 13.45% | 53.5632 | 1305.5 |
| stressed/VOL_05 | -10.66% | 16.02% | 34.05% | 12.02% | 9.35161 | 178.068 |
| stressed/VOL_10 | -10.47% | 16.48% | 36.08% | 11.93% | 6.25283 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.88% | 0.0405257 |
| calibrated | 75.14% | 0.0466502 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3479 | 1957 | 1522 | 48.44% |
| 60m | perp_synchronized_clock | 3479 | 1957 | 1522 | 48.44% |
| 60m | combined_synchronized_clock | 3479 | 1911 | 1568 | 48.82% |
| 15m | perp_original_clock | 3479 | 1957 | 1522 | 48.24% |
| 15m | perp_synchronized_clock | 3479 | 1957 | 1522 | 48.24% |
| 15m | combined_synchronized_clock | 3479 | 1911 | 1568 | 47.36% |

## Data usability pilots

- Options: 1397 captures; usable 7d RR25 in 1228, usable 30d RR25 in 540; 1108 valid hourly changes.
- Liquidations: 2562 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3475}`.
- Exchange stress: 2797/2797 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1745}`. Ratings: `{"low": 1745}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
