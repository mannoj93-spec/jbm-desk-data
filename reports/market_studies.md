# Market studies

Generated 2026-12-24T17:49:44.135Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 366 | 203 | 203 |
| range | collecting (descriptive) | 366 | 192 | 187 |
| state | collecting (descriptive) | 1464 | 450 | 447 |
| paired | collecting (descriptive) | 5856 | 3744 | 3738 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.215939 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00406127 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00148817 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00294275 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.04% | 15.86% | 36.66% | 18.38% | 53.4481 | 1103.04 |
| ordinary/B2_10 | -14.57% | 14.57% | 33.95% | 16.89% | 33.4196 | 867.945 |
| ordinary/VOL_05 | -13.65% | 16.02% | 29.82% | 15.94% | 5.72575 | 98.0562 |
| ordinary/VOL_10 | -14.03% | 16.69% | 32.67% | 16.57% | 3.82846 | 65.5761 |
| stressed/B2_05 | -16.69% | 15.86% | 36.66% | 18.94% | 53.5122 | 1831.46 |
| stressed/B2_10 | -14.98% | 14.55% | 33.95% | 17.24% | 33.464 | 1325.11 |
| stressed/VOL_05 | -13.72% | 16.02% | 29.82% | 15.97% | 5.72922 | 178.068 |
| stressed/VOL_10 | -14.08% | 16.68% | 32.68% | 16.58% | 3.83345 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.66% | 0.0419218 |
| calibrated | 73.80% | 0.0479391 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3738 | 2075 | 1663 | 48.19% |
| 60m | perp_synchronized_clock | 3738 | 2075 | 1663 | 48.19% |
| 60m | combined_synchronized_clock | 3738 | 2027 | 1711 | 48.94% |
| 15m | perp_original_clock | 3738 | 2075 | 1663 | 47.90% |
| 15m | perp_synchronized_clock | 3738 | 2075 | 1663 | 47.90% |
| 15m | combined_synchronized_clock | 3738 | 2027 | 1711 | 47.16% |

## Data usability pilots

- Options: 1463 captures; usable 7d RR25 in 1275, usable 30d RR25 in 605; 1146 valid hourly changes.
- Liquidations: 2735 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3735}`.
- Exchange stress: 2928/2928 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1876}`. Ratings: `{"low": 1876}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
