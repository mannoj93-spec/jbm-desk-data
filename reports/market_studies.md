# Market studies

Generated 2027-01-01T17:08:24.665Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 414 | 251 | 251 |
| range | collecting (descriptive) | 414 | 233 | 227 |
| state | collecting (descriptive) | 1656 | 553 | 551 |
| paired | collecting (descriptive) | 6621 | 4508 | 4503 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.421443 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00496696 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00122675 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00215134 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.43% | 15.51% | 35.53% | 18.38% | 53.0207 | 1196.05 |
| ordinary/B2_10 | -14.74% | 14.56% | 33.25% | 16.89% | 33.3682 | 943.695 |
| ordinary/VOL_05 | -13.70% | 15.60% | 29.09% | 15.94% | 5.5398 | 105.785 |
| ordinary/VOL_10 | -14.26% | 16.09% | 31.74% | 16.57% | 3.43775 | 65.5761 |
| stressed/B2_05 | -17.15% | 15.51% | 35.53% | 18.94% | 53.094 | 1999.16 |
| stressed/B2_10 | -15.20% | 14.55% | 33.26% | 17.24% | 33.413 | 1452.44 |
| stressed/VOL_05 | -13.78% | 15.59% | 29.10% | 15.97% | 5.54331 | 192.112 |
| stressed/VOL_10 | -14.31% | 16.09% | 31.75% | 16.58% | 3.44225 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.01% | 0.0435387 |
| calibrated | 75.77% | 0.0497548 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4503 | 2449 | 2054 | 48.67% |
| 60m | perp_synchronized_clock | 4503 | 2449 | 2054 | 48.67% |
| 60m | combined_synchronized_clock | 4503 | 2386 | 2117 | 49.12% |
| 15m | perp_original_clock | 4503 | 2449 | 2054 | 48.06% |
| 15m | perp_synchronized_clock | 4503 | 2449 | 2054 | 48.06% |
| 15m | combined_synchronized_clock | 4503 | 2386 | 2117 | 47.15% |

## Data usability pilots

- Options: 1655 captures; usable 7d RR25 in 1437, usable 30d RR25 in 717; 1269 valid hourly changes.
- Liquidations: 3311 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4503}`.
- Exchange stress: 3311/3311 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2259}`. Ratings: `{"low": 2259}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
