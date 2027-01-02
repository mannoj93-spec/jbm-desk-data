# Market studies

Generated 2027-01-02T04:48:31.759Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 417 | 254 | 254 |
| range | collecting (descriptive) | 417 | 236 | 229 |
| state | collecting (descriptive) | 1667 | 558 | 557 |
| paired | collecting (descriptive) | 6668 | 4555 | 4550 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.402253 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00506933 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.000869121 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00223901 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.52% | 16.17% | 35.50% | 18.38% | 52.6874 | 1196.05 |
| ordinary/B2_10 | -15.79% | 15.17% | 33.23% | 16.89% | 33.1525 | 943.695 |
| ordinary/VOL_05 | -14.73% | 16.13% | 29.09% | 15.94% | 5.50411 | 105.785 |
| ordinary/VOL_10 | -15.13% | 16.43% | 31.69% | 16.57% | 3.41584 | 65.5761 |
| stressed/B2_05 | -18.24% | 16.17% | 35.50% | 18.94% | 52.762 | 1999.16 |
| stressed/B2_10 | -16.24% | 15.16% | 33.23% | 17.24% | 33.1977 | 1452.44 |
| stressed/VOL_05 | -14.81% | 16.12% | 29.09% | 15.97% | 5.50761 | 192.112 |
| stressed/VOL_10 | -15.18% | 16.43% | 31.69% | 16.58% | 3.42032 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.80% | 0.0436392 |
| calibrated | 75.55% | 0.0498706 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4550 | 2471 | 2079 | 48.68% |
| 60m | perp_synchronized_clock | 4550 | 2471 | 2079 | 48.68% |
| 60m | combined_synchronized_clock | 4550 | 2408 | 2142 | 49.17% |
| 15m | perp_original_clock | 4550 | 2471 | 2079 | 47.96% |
| 15m | perp_synchronized_clock | 4550 | 2471 | 2079 | 47.96% |
| 15m | combined_synchronized_clock | 4550 | 2408 | 2142 | 47.09% |

## Data usability pilots

- Options: 1666 captures; usable 7d RR25 in 1448, usable 30d RR25 in 717; 1277 valid hourly changes.
- Liquidations: 3344 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4547}`.
- Exchange stress: 3334/3334 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2282}`. Ratings: `{"low": 2282}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
