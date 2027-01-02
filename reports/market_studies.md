# Market studies

Generated 2027-01-02T08:27:44.245Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 418 | 255 | 255 |
| range | collecting (descriptive) | 418 | 237 | 230 |
| state | collecting (descriptive) | 1671 | 561 | 558 |
| paired | collecting (descriptive) | 6682 | 4569 | 4564 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.402049 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00490349 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.000881304 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00227323 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.64% | 16.14% | 35.49% | 18.38% | 52.5792 | 1196.05 |
| ordinary/B2_10 | -15.90% | 15.15% | 33.22% | 16.89% | 33.0825 | 943.695 |
| ordinary/VOL_05 | -14.84% | 16.10% | 29.09% | 15.94% | 5.49252 | 105.785 |
| ordinary/VOL_10 | -15.22% | 16.40% | 31.67% | 16.57% | 3.40872 | 65.5761 |
| stressed/B2_05 | -18.36% | 16.14% | 35.49% | 18.94% | 52.6543 | 1999.16 |
| stressed/B2_10 | -16.36% | 15.14% | 33.22% | 17.24% | 33.1278 | 1452.44 |
| stressed/VOL_05 | -14.92% | 16.09% | 29.09% | 15.97% | 5.49602 | 192.112 |
| stressed/VOL_10 | -15.27% | 16.40% | 31.68% | 16.58% | 3.41319 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.48% | 0.0436364 |
| calibrated | 75.65% | 0.0498754 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4564 | 2479 | 2085 | 48.73% |
| 60m | perp_synchronized_clock | 4564 | 2479 | 2085 | 48.73% |
| 60m | combined_synchronized_clock | 4564 | 2417 | 2147 | 49.23% |
| 15m | perp_original_clock | 4564 | 2479 | 2085 | 48.00% |
| 15m | perp_synchronized_clock | 4564 | 2479 | 2085 | 48.00% |
| 15m | combined_synchronized_clock | 4564 | 2417 | 2147 | 47.17% |

## Data usability pilots

- Options: 1670 captures; usable 7d RR25 in 1452, usable 30d RR25 in 717; 1281 valid hourly changes.
- Liquidations: 3356 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4563}`.
- Exchange stress: 3341/3341 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2289}`. Ratings: `{"low": 2289}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
