# Market studies

Generated 2026-12-23T15:19:03.612Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 359 | 196 | 196 |
| range | collecting (descriptive) | 359 | 186 | 180 |
| state | collecting (descriptive) | 1438 | 434 | 431 |
| paired | collecting (descriptive) | 5750 | 3638 | 3633 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.0079359 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.0043016 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00211332 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00273534 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.10% | 15.79% | 36.92% | 18.38% | 53.4785 | 1089.34 |
| ordinary/B2_10 | -15.83% | 14.36% | 34.16% | 16.89% | 33.3178 | 857.11 |
| ordinary/VOL_05 | -14.49% | 16.08% | 30.01% | 15.94% | 5.82044 | 98.0562 |
| ordinary/VOL_10 | -15.02% | 16.69% | 32.84% | 16.57% | 3.89071 | 65.5761 |
| stressed/B2_05 | -17.74% | 15.80% | 36.93% | 18.94% | 53.5409 | 1806.73 |
| stressed/B2_10 | -16.22% | 14.34% | 34.16% | 17.24% | 33.3618 | 1305.5 |
| stressed/VOL_05 | -14.56% | 16.08% | 30.01% | 15.97% | 5.82395 | 178.068 |
| stressed/VOL_10 | -15.07% | 16.68% | 32.85% | 16.58% | 3.89577 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.22% | 0.040927 |
| calibrated | 74.44% | 0.0470343 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3633 | 2023 | 1610 | 48.34% |
| 60m | perp_synchronized_clock | 3633 | 2023 | 1610 | 48.34% |
| 60m | combined_synchronized_clock | 3633 | 1980 | 1653 | 49.04% |
| 15m | perp_original_clock | 3633 | 2023 | 1610 | 48.10% |
| 15m | perp_synchronized_clock | 3633 | 2023 | 1610 | 48.10% |
| 15m | combined_synchronized_clock | 3633 | 1980 | 1653 | 47.37% |

## Data usability pilots

- Options: 1437 captures; usable 7d RR25 in 1264, usable 30d RR25 in 580; 1138 valid hourly changes.
- Liquidations: 2657 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3631}`.
- Exchange stress: 2875/2875 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1823}`. Ratings: `{"low": 1823}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
