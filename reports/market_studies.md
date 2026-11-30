# Market studies

Generated 2026-11-30T16:21:42.477Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 222 | 185 | 185 |
| range | collecting (descriptive) | 222 | 176 | 170 |
| state | collecting (descriptive) | 887 | 418 | 416 |
| paired | collecting (descriptive) | 3546 | 3448 | 3443 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.290743 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00482732 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00193611 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00186974 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.44% | 15.57% | 43.52% | 13.92% | 84.5916 | 1073.14 |
| ordinary/B2_10 | -12.01% | 14.27% | 42.14% | 13.13% | 53.7239 | 857.11 |
| ordinary/VOL_05 | -10.21% | 16.02% | 34.09% | 11.99% | 9.38611 | 98.0562 |
| ordinary/VOL_10 | -9.97% | 16.46% | 36.10% | 11.91% | 6.27149 | 65.5761 |
| stressed/B2_05 | -13.10% | 15.57% | 43.52% | 14.39% | 84.6841 | 1777.51 |
| stressed/B2_10 | -12.42% | 14.25% | 42.15% | 13.45% | 53.7908 | 1305.5 |
| stressed/VOL_05 | -10.28% | 16.01% | 34.09% | 12.02% | 9.39171 | 178.068 |
| stressed/VOL_10 | -10.02% | 16.45% | 36.11% | 11.93% | 6.27963 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.76% | 0.0400379 |
| calibrated | 74.12% | 0.0456955 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3443 | 1933 | 1510 | 48.58% |
| 60m | perp_synchronized_clock | 3443 | 1933 | 1510 | 48.58% |
| 60m | combined_synchronized_clock | 3443 | 1890 | 1553 | 48.94% |
| 15m | perp_original_clock | 3443 | 1933 | 1510 | 48.27% |
| 15m | perp_synchronized_clock | 3443 | 1933 | 1510 | 48.27% |
| 15m | combined_synchronized_clock | 3443 | 1890 | 1553 | 47.30% |

## Data usability pilots

- Options: 886 captures; usable 7d RR25 in 775, usable 30d RR25 in 413; 708 valid hourly changes.
- Liquidations: 2538 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3439}`.
- Exchange stress: 1773/1773 scheduled records. Capture states: `{"missed": 45, "ok": 1728}`. Ratings: `{"low": 1728}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
