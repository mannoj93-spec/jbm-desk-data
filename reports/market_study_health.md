# Market study operational health

Generated 2026-12-31T16:34:37.990Z. Integrity: ok.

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
- v1 published report: fresh; last successful refresh: 2026-12-31T16:34:02.565Z
- state_v2 published report: fresh; last successful refresh: 2026-12-31T16:34:14.735Z
- options_expiry published report: fresh; last successful refresh: 2026-12-31T16:34:15.467Z
- options_30d published report: fresh; last successful refresh: 2026-12-31T16:34:29.809Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 5/5 | 100.0% | 0 |
| range | 6/6 | 100.0% | 0 |
| state | 15/24 | 62.5% | 3 |
| paired | 93/93 | 100.0% | 0 |
| state_v2 | 24/24 | 100.0% | 0 |
| stress | 46/46 | 100.0% | 0 |
| liquidations | 92/92 | 100.0% | 0 |
| options capture | 23/23 | 100.0% | 0 |
| options usability rr25_7d | 8/23 | 34.8% | 0 |
| options usability rr25_30d | 0/23 | 0.0% | 23 |

turnover: scheduled 5; recorded 5; recorded on time 5; abstained 0; eligible 5. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 6; recorded 6; recorded on time 6; abstained 0; eligible 6. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 24; recorded 24; recorded on time 24; abstained 9; eligible 15. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 93; recorded 93; recorded on time 93; abstained 0; eligible 93. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 24; recorded 24; recorded on time 0; abstained 0; eligible 24. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 238/399 | 1 |
| range | 227/400 | 0 |
| state | 530/1600 | 0 |
| paired | 4367/6396 | 3 |
| stress | 2185/3198 | 2 |
| liquidations | 4362/6396 | 4 |
| options | 614/1599 | 0 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- state: 3 consecutive closed opportunities abstained on time in v1 while state-v2 made an eligible forecast in each of those slots (v1 depth selection; warning, not an alert; nothing is credited to v1)
- state: 9/24 recorded closed opportunities abstained in 24h (>20%; operational warning only)
- state: last-24h operational coverage below 80% (not a research threshold)
- options rr25_7d: 8/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- options rr25_30d: 0/23 closed opportunities usable (<80%; quality warning, not a collection outage)
- 3 retained source-quality incidents; affected score windows are listed without changing results

Paired study: 4405 scored forecasts; 3814 unique entries; 971 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 24 forecasts, 9 abstentions; 0 unavailable depth ages. Median/max age in minutes: 29.666666666666664 / 30.216666666666665.
- 9: flow_per_depth: stale-depth: measured 30 min before T (limit 30)

State depth (since_deployment): 1600 forecasts, 541 abstentions; 507 unavailable depth ages. Median/max age in minutes: 30.016666666666666 / 45.85.
- 23: flow_per_depth: stale-depth: measured 31 min before T (limit 30)
- 510: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 2: ret_15m_bp: stale-inputs: latest perp bar closed 47 min before T
- 2: rv_1h_bp: incomplete-or-stale
- 2: flow_per_depth: stale-inputs: latest perp bar closed 47 min before T
- 2: d_oi_1h_pct: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: oi_x_ret: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: flow_per_depth: stale-depth: measured 45 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 40 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 32 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 33 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 44 min before T (limit 30)

State depth (state_v2_last_24h): 24 forecasts, 0 abstentions; 0 unavailable depth ages. Median/max age in minutes: 20.183333333333334 / 29.85.

Selected rr25_7d legs: 8 usable captures, 32 leg observations. Quote age median (ms): 4378.5; relative spread median: 0.08166666666666667. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 0 usable captures, 0 leg observations. Quote age median (ms): None; relative spread median: None. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 1062 scores reproduced.

State v2 evidence: 1062/1680 scored observations for the frozen minimum interval threshold; 6/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 16 usable / 188 attempted / 188 selected in 24h; median/p90 source lag (ms): 554.0 / 618.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
