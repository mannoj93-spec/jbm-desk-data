# JBM desk report — 2026-12-31 07:22Z
Window 2026-12-24 07:22Z → 2026-12-31 07:22Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-31 07:22Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-31 07:00Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-31 07:14Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-31 07:00Z | 21 min |
| snapshots | 2026-12-31 06:59Z | 22 min |
| 1-minute prices (BTC perp) | 2026-12-31 07:00Z | 21 min |
| Deribit options | 2026-12-31 07:00Z | 22 min |
| Hyperliquid account sample | 2026-12-31 07:00Z | 21 min |
| Hyperliquid enrichment | 2026-12-31 07:00Z | 21 min |
| OKX insurance fund | 2026-12-30 08:00Z | 1401 min |
| OKX liquidation orders | 2026-12-31 06:59Z | 22 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-31 07:14Z | 7 min |

## 1. Collection health
661 routine runs in window, by trigger: schedule 28, workflow_dispatch 633.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-24 07:22Z → 2026-12-31 07:22Z | `7,22,37,52 * * * *` | 670 | 28 (4%) | 657/669 slot intervals; 2 not yet assessed (after the input cutoff) | 2/661 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-31 06:59Z; report clock 2026-12-31 07:22Z: wall-clock lag 23 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 363.2, p90 461.0, max 629.9.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 19.1, max 42.6.
Runtime per routine run (s): median 107, p90 116, max 148; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3018, api.hyperliquid.xyz 14 across 661 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 661/661 | ok |
| binance_BTCUSDC | 661/661 | ok |
| binance_BTCUSDT | 661/661 | ok |
| binance_BTCUSD_PERP | 661/661 | ok |
| binance_coinm_prem | 661/661 | ok |
| binance_usdc_prem | 661/661 | ok |
| binance_usdt_prem | 661/661 | ok |
| bingx | 661/661 | ok |
| bitfinex_margin | 661/661 | ok |
| bitget_USDC | 661/661 | ok |
| bitget_USDT | 661/661 | ok |
| cross_binance_ETHUSDT | 661/661 | ok |
| cross_binance_SOLUSDT | 661/661 | ok |
| cross_hl_ETH | 660/661 | ok |
| cross_hl_SOL | 660/661 | ok |
| depth_binance_usdt | 661/661 | ok |
| depth_okx_usdt_swap | 661/661 | ok |
| deribit | 661/661 | ok |
| dydx | 661/661 | ok |
| gate | 661/661 | ok |
| hl_predicted_fundings | 661/661 | ok |
| htx | 660/661 | ok |
| hyperliquid | 660/661 | ok |
| kraken | 661/661 | ok |
| kucoin | 661/661 | ok |
| okx_BTC-USD-SWAP | 661/661 | ok |
| okx_BTC-USDT-SWAP | 661/661 | ok |
| paradex | 661/661 | ok |
| premium_parts | 661/661 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-31 00:00Z | 568 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-31 00:00Z | 568 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-31 06:00Z | 3132 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-31 06:50Z | 37587 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-31 06:00Z | 3130 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-31 06:50Z | 37570 | 17 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-31 05:00Z | 3132 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-31 06:50Z | 37587 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-31 06:00Z | 3132 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-31 06:50Z | 37587 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-31 06:00Z | 3132 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-31 06:50Z | 37586 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-31 05:00Z | 3107 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-31 00:00Z | 576 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-31 05:00Z | 5267 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-31 05:00Z | 5267 | 0 | 0 |

## 3. Forced-flow retention and revision
331369 distinct liquidation observations; 103 retained boundary probes.
- 2026-12-27 00:15Z: 0.99 days, 18 pages (observed source boundary).
- 2026-12-28 00:14Z: 1.0 days, 17 pages (observed source boundary).
- 2026-12-29 00:13Z: 0.97 days, 29 pages (observed source boundary).
- 2026-12-30 00:14Z: 0.97 days, 22 pages (observed source boundary).
- 2026-12-31 00:14Z: 0.94 days, 27 pages (observed source boundary).
Observed later revision after first live capture: n=59 active hours; mean 9.4%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 661 stored snapshots in 168 distinct hours from 2026-12-24 07:31Z to 2026-12-31 06:59Z; latest 795 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 661 stored snapshots in 168 distinct hours from 2026-12-24 07:31Z to 2026-12-31 06:59Z; latest 23 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10056 bars 2026-12-24 07:23Z → 2026-12-31 06:58Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10056 bars 2026-12-24 07:23Z → 2026-12-31 06:58Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10056 bars 2026-12-24 07:23Z → 2026-12-31 06:58Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10056 bars 2026-12-24 07:23Z → 2026-12-31 06:58Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10056 bars 2026-12-24 07:23Z → 2026-12-31 06:58Z; 0 missing minutes inside the span.
- Deribit options schema 2: 661 runs; latest 795 with OI, 151 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 167.
- Hyperliquid sample v2: 661 snapshots; account checks by state ok_btc 15158, ok_flat 101476, ok_other 8956; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 306, ledger ok 967, twap failed 3, twap not_attempted 2, twap ok 5332.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 17 runs in window; latest 2026-12-31 07:14Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-28.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.94 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-31 03:55Z, over 90 minutes before this report.
- history deribit_dvol_1h: 661/661 routine run(s), 2026-12-24 07:31Z → 2026-12-31 06:59Z; latest: HTTP 400 (error: {'code': 13025, 'message': 'method_switched_off_by_admin'})
- rate limit www.deribit.com: 660/661 routine run(s), 2026-12-24 07:31Z → 2026-12-31 06:59Z; latest: 4 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 2/661 routine run(s), 2026-12-27 13:44Z → 2026-12-30 13:44Z; latest: 5 rate-limited response(s); absent from the latest run
- run gap_binance_openInterestHist_5m: 1/661 routine run(s), 2026-12-29 04:13Z; latest: 1 absent intervals in source response; retained rows, review report and retry --backfill; absent from the latest run
- snapshot hyperliquid: 1/661 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: HTTP 429; deadline reached; absent from the latest run
- snapshot cross_hl_ETH: 1/661 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- snapshot cross_hl_SOL: 1/661 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- snapshot htx: 1/661 routine run(s), 2026-12-24 16:58Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 17 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
