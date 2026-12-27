# Market studies

Generated 2026-12-27T01:48:31.210Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 380 | 217 | 217 |
| range | collecting (descriptive) | 380 | 203 | 199 |
| state | collecting (descriptive) | 1520 | 476 | 473 |
| paired | collecting (descriptive) | 6080 | 3968 | 3962 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.220704 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00428757 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00139585 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00260285 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.24% | 15.72% | 36.34% | 18.38% | 53.3701 | 1130.89 |
| ordinary/B2_10 | -14.79% | 14.50% | 33.70% | 16.89% | 34.1824 | 911.774 |
| ordinary/VOL_05 | -13.75% | 15.78% | 29.49% | 15.94% | 5.5412 | 98.0562 |
| ordinary/VOL_10 | -14.15% | 16.52% | 32.38% | 16.57% | 3.70659 | 65.5761 |
| stressed/B2_05 | -16.91% | 15.72% | 36.34% | 18.94% | 53.4377 | 1881.68 |
| stressed/B2_10 | -15.23% | 14.49% | 33.70% | 17.24% | 34.2262 | 1394.71 |
| stressed/VOL_05 | -13.82% | 15.77% | 29.49% | 15.97% | 5.5446 | 178.068 |
| stressed/VOL_10 | -14.20% | 16.51% | 32.39% | 16.58% | 3.71143 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.37% | 0.0424582 |
| calibrated | 74.87% | 0.0485217 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3962 | 2182 | 1780 | 48.26% |
| 60m | perp_synchronized_clock | 3962 | 2182 | 1780 | 48.26% |
| 60m | combined_synchronized_clock | 3962 | 2133 | 1829 | 48.90% |
| 15m | perp_original_clock | 3962 | 2182 | 1780 | 47.89% |
| 15m | perp_synchronized_clock | 3962 | 2182 | 1780 | 47.89% |
| 15m | combined_synchronized_clock | 3962 | 2133 | 1829 | 47.07% |

## Data usability pilots

- Options: 1519 captures; usable 7d RR25 in 1330, usable 30d RR25 in 639; 1191 valid hourly changes.
- Liquidations: 2903 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3959}`.
- Exchange stress: 3040/3040 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1988}`. Ratings: `{"low": 1988}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
