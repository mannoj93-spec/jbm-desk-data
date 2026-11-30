# JBM desk report — 2026-11-30 08:50Z
Window 2026-11-23 08:50Z → 2026-11-30 08:50Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-11-30 08:50Z by report-2.6.2-2026-10-19 (weekly report; desk range forecasts are scored hourly by range-score.yml and only summarised here). Input cutoff: 2026-11-30 08:45Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-11-29 20:51Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-11-30 08:45Z | 5 min |
| snapshots | 2026-11-30 08:44Z | 6 min |
| 1-minute prices (BTC perp) | 2026-11-30 08:45Z | 5 min |
| Deribit options | 2026-11-30 08:44Z | 6 min |
| Hyperliquid account sample | 2026-11-30 08:45Z | 5 min |
| Hyperliquid enrichment | 2026-11-30 08:45Z | 5 min |
| OKX insurance fund | 2026-11-30 08:45Z | 5 min |
| OKX liquidation orders | 2026-11-30 08:44Z | 6 min |
| research lab (lab-2.2-2026-09-24) | 2026-11-29 20:51Z | 718 min |

## 1. Collection health
676 routine runs in window, by trigger: schedule 20, workflow_dispatch 656.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-11-23 08:50Z → 2026-11-30 08:50Z | `7,22,37,52 * * * *` | 671 | 20 (3%) | 671/671 slot intervals | 2/676 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-11-30 08:43Z; report clock 2026-11-30 08:50Z: wall-clock lag 7 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 502.6, p90 589.8, max 631.6.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.5, max 23.5.
Runtime per routine run (s): median 106, p90 120, max 286; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3033, api.hyperliquid.xyz 7 across 676 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 1.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 676/676 | ok |
| binance_BTCUSDC | 676/676 | ok |
| binance_BTCUSDT | 676/676 | ok |
| binance_BTCUSD_PERP | 676/676 | ok |
| binance_coinm_prem | 676/676 | ok |
| binance_usdc_prem | 676/676 | ok |
| binance_usdt_prem | 676/676 | ok |
| bingx | 676/676 | ok |
| bitfinex_margin | 676/676 | ok |
| bitget_USDC | 676/676 | ok |
| bitget_USDT | 676/676 | ok |
| cross_binance_ETHUSDT | 676/676 | ok |
| cross_binance_SOLUSDT | 676/676 | ok |
| cross_hl_ETH | 676/676 | ok |
| cross_hl_SOL | 676/676 | ok |
| depth_binance_usdt | 676/676 | ok |
| depth_okx_usdt_swap | 676/676 | ok |
| deribit | 674/676 | ok |
| dydx | 676/676 | ok |
| gate | 676/676 | ok |
| hl_predicted_fundings | 676/676 | ok |
| htx | 676/676 | ok |
| hyperliquid | 676/676 | ok |
| kraken | 676/676 | ok |
| kucoin | 676/676 | ok |
| okx_BTC-USD-SWAP | 676/676 | ok |
| okx_BTC-USDT-SWAP | 676/676 | ok |
| paradex | 676/676 | ok |
| premium_parts | 675/676 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-11-30 08:00Z | 476 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-11-30 08:00Z | 476 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-11-30 08:00Z | 2390 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-11-30 08:35Z | 28680 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-11-30 08:00Z | 2388 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-11-30 08:35Z | 28664 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-11-30 07:00Z | 2390 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-11-30 08:35Z | 28680 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-11-30 08:00Z | 2390 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-11-30 08:35Z | 28680 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-11-30 08:00Z | 2390 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-11-30 08:35Z | 28679 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-11-30 07:00Z | 2365 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-11-30 08:00Z | 484 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-11-30 07:00Z | 4525 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-11-30 07:00Z | 4525 | 0 | 0 |

## 3. Forced-flow retention and revision
168345 distinct liquidation observations; 73 retained boundary probes.
- 2026-11-26 00:16Z: 0.96 days, 57 pages (observed source boundary).
- 2026-11-27 00:13Z: 1.0 days, 20 pages (observed source boundary).
- 2026-11-28 00:00Z: 1.0 days, 36 pages (observed source boundary).
- 2026-11-29 00:13Z: 0.96 days, 12 pages (observed source boundary).
- 2026-11-30 00:13Z: 0.95 days, 27 pages (observed source boundary).
Observed later revision after first live capture: n=48 active hours; mean 10.3%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 674 stored snapshots in 169 distinct hours from 2026-11-23 08:58Z to 2026-11-30 08:43Z; latest 759 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 676 stored snapshots in 169 distinct hours from 2026-11-23 08:58Z to 2026-11-30 08:43Z; latest 19 BTC positions in top 190; 1 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10072 bars 2026-11-23 08:51Z → 2026-11-30 08:42Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10072 bars 2026-11-23 08:51Z → 2026-11-30 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10072 bars 2026-11-23 08:51Z → 2026-11-30 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10072 bars 2026-11-23 08:51Z → 2026-11-30 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10072 bars 2026-11-23 08:51Z → 2026-11-30 08:42Z; 0 missing minutes inside the span.
- Deribit options schema 2: 674 runs; latest 759 with OI, 153 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 676 snapshots; account checks by state failed 1, ok_btc 14032, ok_flat 104026, ok_other 10381; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 327, ledger ok 1003, twap not_attempted 9, twap ok 5421.
- OKX insurance fund rows: regular_update 676.
- Research lab: 13 runs in window; latest 2026-11-29 20:51Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Scored: 1016 total; 3 this report. Pending/retryable: 25. Late registrations: 0.
- range-rc1d-24h-20261129T0800Z: scored; forecast SHA-256 2350842608453cda3372a339de3a1469f6dd183c6dc9fb1887bfe183080caf38.
  - B2 range model range-11.1.0: realized ln(H/L) 0.04674; inside q10-q90: True; pinball q10/q50/q90 0.00283/0.00822/0.00095; |q50 - realized| 0.01534; |ln q50 - ln realized| 0.3979 (E2 primary); QLIKE 0.4205.
  - B0 persistence baseline: realized ln(H/L) 0.04674; inside q10-q90: True; pinball q10/q50/q90 0.00236/0.00201/0.00385; |q50 - realized| 0.00281; |ln q50 - ln realized| 0.0619 (E2 primary); QLIKE 0.0080.
- range-rc1d-4h-20261130T0400Z: scored; forecast SHA-256 1d8e0f3f5e8be0319fbd5c1511bdb049318e9beb1dd41c90501de2ca5fa7086b.
  - B2 range model range-11.1.0: realized ln(H/L) 0.02099; inside q10-q90: True; pinball q10/q50/q90 0.00119/0.00262/0.00107; |q50 - realized| 0.00453; |ln q50 - ln realized| 0.2432 (E2 primary); QLIKE 0.1400.
  - B0 persistence baseline: realized ln(H/L) 0.02099; inside q10-q90: True; pinball q10/q50/q90 0.00135/0.00333/0.00108; |q50 - realized| 0.00604; |ln q50 - ln realized| 0.3396 (E2 primary); QLIKE 0.2931.
- range-rc1d-72h-20261127T0800Z: scored; forecast SHA-256 0e22b8b0fe014032a636814755946b44fefe69e73b3e52ec39f1544fe6b6197f.
  - B2 range model range-11.1.0: realized ln(H/L) 0.06257; inside q10-q90: True; pinball q10/q50/q90 0.00285/0.00465/0.00332; |q50 - realized| 0.00676; |ln q50 - ln realized| 0.1144 (E2 primary); QLIKE 0.0283.
  - B0 persistence baseline: realized ln(H/L) 0.06257; inside q10-q90: True; pinball q10/q50/q90 0.00180/0.00585/0.00839; |q50 - realized| 0.01556; |ln q50 - ln realized| 0.2221 (E2 primary); QLIKE 0.0855.

## 5. Pre-registered research tests
Post-registration labels describe timing only. Custom test code can bypass context helpers; leakage, episode independence and causal validity require review.
No research tests completed successfully.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.95 days. This is not a guarantee of future availability.
- Review newly scored forecasts and retained evidence. A small sample is not calibration.

## 7. Alerts
- Collector stale: last scheduled run 2026-11-30 03:41Z, over 90 minutes before this report.
- history deribit_dvol_1h: 676/676 routine run(s), 2026-11-23 08:58Z → 2026-11-30 08:43Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 673/676 routine run(s), 2026-11-23 08:58Z → 2026-11-30 08:43Z; latest: 5 rate-limited response(s)
- snapshot premium_parts: 1/676 routine run(s), 2026-11-28 04:13Z; latest: RuntimeError: deadline reached; absent from the latest run
- forward book hl_positions: 1/676 routine run(s), 2026-11-27 17:13Z; latest: degraded: 1/190 accounts failed, malformed or not attempted; absent from the latest run
- rate limit api.hyperliquid.xyz: 1/676 routine run(s), 2026-11-27 17:13Z; latest: 7 rate-limited response(s); absent from the latest run
- snapshot deribit: 2/676 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 2/676 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
