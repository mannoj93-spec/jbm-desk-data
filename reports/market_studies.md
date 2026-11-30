# Market studies

Generated 2026-11-30T04:47:54.387Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 219 | 182 | 182 |
| range | collecting (descriptive) | 219 | 173 | 167 |
| state | collecting (descriptive) | 875 | 415 | 415 |
| paired | collecting (descriptive) | 3500 | 3402 | 3397 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.284802 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00453718 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00187199 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00176626 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.06% | 15.68% | 43.79% | 13.92% | 85.1749 | 1068.07 |
| ordinary/B2_10 | -11.65% | 14.37% | 42.41% | 13.13% | 54.4158 | 857.11 |
| ordinary/VOL_05 | -9.80% | 16.13% | 34.22% | 11.99% | 9.50792 | 98.0562 |
| ordinary/VOL_10 | -9.49% | 16.56% | 36.21% | 11.91% | 6.35289 | 65.5761 |
| stressed/B2_05 | -12.72% | 15.68% | 43.79% | 14.39% | 85.266 | 1768.35 |
| stressed/B2_10 | -12.06% | 14.35% | 42.42% | 13.45% | 54.4824 | 1305.5 |
| stressed/VOL_05 | -9.87% | 16.12% | 34.23% | 12.02% | 9.51357 | 178.068 |
| stressed/VOL_10 | -9.54% | 16.55% | 36.22% | 11.93% | 6.36114 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.26% | 0.0400472 |
| calibrated | 73.65% | 0.0454296 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3397 | 1911 | 1486 | 48.61% |
| 60m | perp_synchronized_clock | 3397 | 1911 | 1486 | 48.61% |
| 60m | combined_synchronized_clock | 3397 | 1871 | 1526 | 48.96% |
| 15m | perp_original_clock | 3397 | 1911 | 1486 | 48.40% |
| 15m | perp_synchronized_clock | 3397 | 1911 | 1486 | 48.40% |
| 15m | combined_synchronized_clock | 3397 | 1871 | 1526 | 47.41% |

## Data usability pilots

- Options: 874 captures; usable 7d RR25 in 763, usable 30d RR25 in 413; 696 valid hourly changes.
- Liquidations: 2502 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3391}`.
- Exchange stress: 1750/1750 scheduled records. Capture states: `{"missed": 45, "ok": 1705}`. Ratings: `{"low": 1705}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
