# Market studies

Generated 2026-12-25T23:18:45.041Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 373 | 210 | 210 |
| range | collecting (descriptive) | 373 | 198 | 193 |
| state | collecting (descriptive) | 1494 | 463 | 461 |
| paired | collecting (descriptive) | 5974 | 3862 | 3857 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.264103 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00412915 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00150719 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00281955 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.28% | 15.82% | 36.34% | 18.38% | 52.9132 | 1108.45 |
| ordinary/B2_10 | -14.70% | 14.55% | 33.69% | 16.89% | 33.4632 | 878.107 |
| ordinary/VOL_05 | -13.77% | 15.96% | 29.65% | 15.94% | 5.63222 | 98.0562 |
| ordinary/VOL_10 | -14.17% | 16.69% | 32.52% | 16.57% | 3.76672 | 65.5761 |
| stressed/B2_05 | -16.94% | 15.82% | 36.35% | 18.94% | 52.9801 | 1841.21 |
| stressed/B2_10 | -15.12% | 14.53% | 33.69% | 17.24% | 33.5072 | 1343.5 |
| stressed/VOL_05 | -13.84% | 15.95% | 29.65% | 15.97% | 5.63566 | 178.068 |
| stressed/VOL_10 | -14.22% | 16.68% | 32.53% | 16.58% | 3.77163 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.54% | 0.0424641 |
| calibrated | 74.61% | 0.0484885 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3857 | 2124 | 1733 | 48.02% |
| 60m | perp_synchronized_clock | 3857 | 2124 | 1733 | 48.02% |
| 60m | combined_synchronized_clock | 3857 | 2078 | 1779 | 48.75% |
| 15m | perp_original_clock | 3857 | 2124 | 1733 | 47.69% |
| 15m | perp_synchronized_clock | 3857 | 2124 | 1733 | 47.69% |
| 15m | combined_synchronized_clock | 3857 | 2078 | 1779 | 46.92% |

## Data usability pilots

- Options: 1493 captures; usable 7d RR25 in 1304, usable 30d RR25 in 613; 1172 valid hourly changes.
- Liquidations: 2825 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3855}`.
- Exchange stress: 2987/2987 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1935}`. Ratings: `{"low": 1935}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
