# Market study operational health

Generated 2026-12-24T23:59:28.518Z. Integrity: ok.

Operational diagnostics only; frozen study results and launch clocks are unchanged.
Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.

Paused: False

## Alerts
None.
- v1 verification: ok
- state_v2 verification: ok
- options_expiry verification: ok
- options_30d verification: ok
- immediate_books verification: ok
- source_quality verification: ok
- report_freshness verification: ok
- v1 published report: fresh; last successful refresh: 2026-12-24T23:58:47.710Z
- state_v2 published report: fresh; last successful refresh: 2026-12-24T23:59:01.963Z
- options_expiry published report: fresh; last successful refresh: 2026-12-24T23:59:02.853Z
- options_30d published report: fresh; last successful refresh: 2026-12-24T23:59:19.532Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 6/6 | 100.0% | 0 |
| range | 5/6 | 83.3% | 0 |
| state | 12/24 | 50.0% | 2 |
| paired | 94/94 | 100.0% | 0 |
| state_v2 | 24/24 | 100.0% | 0 |
| stress | 47/47 | 100.0% | 0 |
| liquidations | 96/96 | 100.0% | 0 |
| options capture | 23/23 | 100.0% | 0 |
| options usability rr25_7d | 14/23 | 60.9% | 0 |
| options usability rr25_30d | 17/23 | 73.9% | 6 |

turnover: scheduled 6; recorded 6; recorded on time 6; abstained 0; eligible 6. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 6; recorded 6; recorded on time 6; abstained 0; eligible 5. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 24; recorded 24; recorded on time 24; abstained 12; eligible 12. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 94; recorded 94; recorded on time 94; abstained 0; eligible 94. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 24; recorded 24; recorded on time 0; abstained 0; eligible 24. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 198/359 | 0 |
| range | 193/359 | 0 |
| state | 440/1439 | 0 |
| paired | 3726/5754 | 2 |
| stress | 1864/2877 | 1 |
| liquidations | 3722/5756 | 0 |
| options | 505/1438 | 0 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- state: 2 consecutive closed opportunities abstained on time in v1 while state-v2 made an eligible forecast in each of those slots (v1 depth selection; warning, not an alert; nothing is credited to v1)
- state: 12/24 recorded closed opportunities abstained in 24h (>20%; operational warning only)
- state: last-24h operational coverage below 80% (not a research threshold)
- options rr25_7d: 14/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- options rr25_30d: 17/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- 3 retained source-quality incidents; affected score windows are listed without changing results

Paired study: 3764 scored forecasts; 3263 unique entries; 833 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 24 forecasts, 12 abstentions; 0 unavailable depth ages. Median/max age in minutes: 30.0 / 30.316666666666666.
- 12: flow_per_depth: stale-depth: measured 30 min before T (limit 30)

State depth (since_deployment): 1439 forecasts, 471 abstentions; 506 unavailable depth ages. Median/max age in minutes: 30.1 / 45.85.
- 21: flow_per_depth: stale-depth: measured 31 min before T (limit 30)
- 444: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 2: ret_15m_bp: stale-inputs: latest perp bar closed 47 min before T
- 2: rv_1h_bp: incomplete-or-stale
- 2: flow_per_depth: stale-inputs: latest perp bar closed 47 min before T
- 2: d_oi_1h_pct: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: oi_x_ret: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 1: flow_per_depth: stale-depth: measured 45 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 40 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 32 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 33 min before T (limit 30)

State depth (state_v2_last_24h): 24 forecasts, 0 abstentions; 0 unavailable depth ages. Median/max age in minutes: 17.1 / 29.966666666666665.

Selected rr25_7d legs: 15 usable captures, 60 leg observations. Quote age median (ms): 4715.5; relative spread median: 0.0833333333333334. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 17 usable captures, 68 leg observations. Quote age median (ms): 4415.5; relative spread median: 0.04255319148936164. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 904 scores reproduced.

State v2 evidence: 904/1680 scored observations for the frozen minimum interval threshold; 5/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 13 usable / 180 attempted / 180 selected in 24h; median/p90 source lag (ms): 522 / 604.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
