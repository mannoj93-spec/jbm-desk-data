# Market studies

Generated 2027-01-02T14:18:42.869Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 419 | 256 | 256 |
| range | collecting (descriptive) | 419 | 238 | 232 |
| state | collecting (descriptive) | 1677 | 564 | 562 |
| paired | collecting (descriptive) | 6706 | 4593 | 4588 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.390698 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.0040924 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.000792446 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00243843 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.47% | 16.12% | 35.49% | 18.38% | 52.8336 | 1202.91 |
| ordinary/B2_10 | -15.76% | 15.13% | 33.21% | 16.89% | 33.0125 | 943.695 |
| ordinary/VOL_05 | -14.71% | 16.08% | 29.09% | 15.94% | 5.48093 | 105.785 |
| ordinary/VOL_10 | -15.11% | 16.38% | 31.65% | 16.57% | 3.40159 | 65.5761 |
| stressed/B2_05 | -18.19% | 16.12% | 35.50% | 18.94% | 52.9083 | 2011.51 |
| stressed/B2_10 | -16.22% | 15.12% | 33.21% | 17.24% | 33.0579 | 1452.44 |
| stressed/VOL_05 | -14.78% | 16.07% | 29.09% | 15.97% | 5.48442 | 192.112 |
| stressed/VOL_10 | -15.15% | 16.37% | 31.66% | 16.58% | 3.40605 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.84% | 0.0435518 |
| calibrated | 75.00% | 0.0498057 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4588 | 2490 | 2098 | 48.76% |
| 60m | perp_synchronized_clock | 4588 | 2490 | 2098 | 48.76% |
| 60m | combined_synchronized_clock | 4588 | 2427 | 2161 | 49.32% |
| 15m | perp_original_clock | 4588 | 2490 | 2098 | 47.95% |
| 15m | perp_synchronized_clock | 4588 | 2490 | 2098 | 47.95% |
| 15m | combined_synchronized_clock | 4588 | 2427 | 2161 | 47.10% |

## Data usability pilots

- Options: 1676 captures; usable 7d RR25 in 1458, usable 30d RR25 in 717; 1287 valid hourly changes.
- Liquidations: 3374 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4587}`.
- Exchange stress: 3353/3353 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2301}`. Ratings: `{"low": 2301}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
