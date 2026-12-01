# Market study operational health

Generated 2026-12-01T14:57:23.431Z. Integrity: ok.

Operational diagnostics only; frozen study results and launch clocks are unchanged.
Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.

Paused: False

## Alerts
- No successful study preparation in 45 minutes
- turnover: 4 consecutive closed opportunities missed
- range: 4 consecutive closed opportunities missed
- range: 3 scores overdue by more than two hours
- state: 14 consecutive closed opportunities missed
- state: 2 scores overdue by more than two hours
- paired: 57 consecutive closed opportunities missed
- paired: 5 scores overdue by more than two hours
- stress: consecutive capture opportunities missed or unusable
- liquidations: consecutive capture opportunities missed or unusable
- options: consecutive capture opportunities missed or unusable
- No successful state-v2 preparation in 45 minutes
- State v2: consecutive closed opportunities not eligible
- State v2: 5 scores overdue by more than two hours
- Options pilot collection heartbeat older than 45 minutes
- Options pilot missed two consecutive closed captures
- 30-day pilot collection heartbeat older than 45 minutes
- 30-day pilot missed two consecutive closed captures
- v1 verification: ok
- state_v2 verification: ok
- options_expiry verification: ok
- options_30d verification: ok
- immediate_books verification: ok
- source_quality verification: ok
- report_freshness verification: ok
- v1 published report: stale; last successful refresh: 2026-12-01T00:03:59.008Z
- state_v2 published report: stale; last successful refresh: 2026-12-01T00:04:12.205Z
- options_expiry published report: stale; last successful refresh: 2026-12-01T00:04:13.077Z
- options_30d published report: stale; last successful refresh: 2026-12-01T00:04:29.603Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 2/6 | 33.3% | 4 |
| range | 2/6 | 33.3% | 4 |
| state | 4/24 | 16.7% | 14 |
| paired | 37/94 | 39.4% | 57 |
| state_v2 | 10/24 | 41.7% | 14 |
| stress | 19/47 | 40.4% | 28 |
| liquidations | 40/96 | 41.7% | 14 |
| options capture | 9/23 | 39.1% | 14 |
| options usability rr25_7d | 9/23 | 39.1% | 14 |
| options usability rr25_30d | 0/23 | 0.0% | 23 |

turnover: scheduled 6; recorded 2; recorded on time 2; abstained 0; eligible 2. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 6; recorded 2; recorded on time 2; abstained 0; eligible 2. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 24; recorded 10; recorded on time 10; abstained 6; eligible 4. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 94; recorded 37; recorded on time 37; abstained 0; eligible 37. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 24; recorded 10; recorded on time 0; abstained 0; eligible 10. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 180/219 | 0 |
| range | 177/219 | 0 |
| state | 409/878 | 0 |
| paired | 3439/3510 | 0 |
| stress | 1721/1755 | 0 |
| liquidations | 3434/3512 | 0 |
| options | 345/877 | 0 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- turnover: last-24h operational coverage below 80% (not a research threshold)
- range: last-24h operational coverage below 80% (not a research threshold)
- state: 6/10 recorded closed opportunities abstained in 24h (>20%; operational warning only)
- state: last-24h operational coverage below 80% (not a research threshold)
- paired: last-24h operational coverage below 80% (not a research threshold)
- options rr25_7d: 9/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- options rr25_30d: 0/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- 3 retained source-quality incidents; affected score windows are listed without changing results
- v1 published report stale: last successful refresh 2026-12-01T00:03:59.008Z
- state_v2 published report stale: last successful refresh 2026-12-01T00:04:12.205Z
- options_expiry published report stale: last successful refresh 2026-12-01T00:04:13.077Z
- options_30d published report stale: last successful refresh 2026-12-01T00:04:29.603Z

Paired study: 3474 scored forecasts; 3020 unique entries; 771 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 10 forecasts, 6 abstentions; 0 unavailable depth ages. Median/max age in minutes: 30.233333333333334 / 30.516666666666666.
- 6: flow_per_depth: stale-depth: measured 30 min before T (limit 30)

State depth (since_deployment): 864 forecasts, 454 abstentions; 3 unavailable depth ages. Median/max age in minutes: 30.3 / 45.85.
- 21: flow_per_depth: stale-depth: measured 31 min before T (limit 30)
- 427: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 2: ret_15m_bp: stale-inputs: latest perp bar closed 47 min before T
- 2: rv_1h_bp: incomplete-or-stale
- 2: flow_per_depth: stale-inputs: latest perp bar closed 47 min before T
- 2: d_oi_1h_pct: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: oi_x_ret: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 1: flow_per_depth: stale-depth: measured 45 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 40 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 32 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 33 min before T (limit 30)

State depth (state_v2_last_24h): 10 forecasts, 0 abstentions; 0 unavailable depth ages. Median/max age in minutes: 15.466666666666665 / 29.516666666666666.

Selected rr25_7d legs: 9 usable captures, 36 leg observations. Quote age median (ms): 4498.5; relative spread median: 0.06451612903225812. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 0 usable captures, 0 leg observations. Quote age median (ms): None; relative spread median: None. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 831 scores reproduced.

State v2 evidence: 831/1680 scored observations for the frozen minimum interval threshold; 4/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 16 usable / 192 attempted / 192 selected in 24h; median/p90 source lag (ms): 552.5 / 813.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
