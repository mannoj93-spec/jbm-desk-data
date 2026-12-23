# JBM desk report — 2026-12-23 14:26Z
Window 2026-12-16 14:26Z → 2026-12-23 14:26Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-23 14:26Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-23 14:01Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-23 14:16Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-23 14:01Z | 26 min |
| snapshots | 2026-12-23 14:00Z | 27 min |
| 1-minute prices (BTC perp) | 2026-12-23 14:01Z | 26 min |
| Deribit options | 2026-12-23 14:00Z | 26 min |
| Hyperliquid account sample | 2026-12-23 14:01Z | 26 min |
| Hyperliquid enrichment | 2026-12-23 14:01Z | 26 min |
| OKX insurance fund | 2026-12-23 08:00Z | 386 min |
| OKX liquidation orders | 2026-12-23 14:00Z | 27 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-23 14:16Z | 10 min |

## 1. Collection health
680 routine runs in window, by trigger: schedule 31, workflow_dispatch 649.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-16 14:26Z → 2026-12-23 14:26Z | `7,22,37,52 * * * *` | 670 | 31 (5%) | 664/669 slot intervals; 2 not yet assessed (after the input cutoff) | 1/680 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-23 13:59Z; report clock 2026-12-23 14:26Z: wall-clock lag 27 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 339.8, p90 454.9, max 579.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 16.5, max 29.6.
Runtime per routine run (s): median 108, p90 118, max 141; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3090, api.hyperliquid.xyz 5 across 680 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 680/680 | ok |
| binance_BTCUSDC | 680/680 | ok |
| binance_BTCUSDT | 680/680 | ok |
| binance_BTCUSD_PERP | 680/680 | ok |
| binance_coinm_prem | 680/680 | ok |
| binance_usdc_prem | 680/680 | ok |
| binance_usdt_prem | 680/680 | ok |
| bingx | 680/680 | ok |
| bitfinex_margin | 680/680 | ok |
| bitget_USDC | 680/680 | ok |
| bitget_USDT | 680/680 | ok |
| cross_binance_ETHUSDT | 680/680 | ok |
| cross_binance_SOLUSDT | 680/680 | ok |
| cross_hl_ETH | 680/680 | ok |
| cross_hl_SOL | 680/680 | ok |
| depth_binance_usdt | 680/680 | ok |
| depth_okx_usdt_swap | 680/680 | ok |
| deribit | 680/680 | ok |
| dydx | 680/680 | ok |
| gate | 680/680 | ok |
| hl_predicted_fundings | 680/680 | ok |
| htx | 679/680 | ok |
| hyperliquid | 680/680 | ok |
| kraken | 680/680 | ok |
| kucoin | 680/680 | ok |
| okx_BTC-USD-SWAP | 680/680 | ok |
| okx_BTC-USDT-SWAP | 680/680 | ok |
| paradex | 680/680 | ok |
| premium_parts | 676/680 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-23 08:00Z | 545 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-23 08:00Z | 545 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-23 13:00Z | 2947 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-23 13:50Z | 35367 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-23 13:00Z | 2945 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-23 13:50Z | 35351 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-23 12:00Z | 2947 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-23 13:50Z | 35367 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-23 13:00Z | 2947 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-23 13:50Z | 35367 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-23 13:00Z | 2947 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-23 13:50Z | 35366 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-23 12:00Z | 2922 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-23 08:00Z | 553 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-23 13:00Z | 5083 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-23 13:00Z | 5083 | 0 | 0 |

## 3. Forced-flow retention and revision
309792 distinct liquidation observations; 95 retained boundary probes.
- 2026-12-19 00:15Z: 0.99 days, 45 pages (observed source boundary).
- 2026-12-20 00:06Z: 0.98 days, 23 pages (observed source boundary).
- 2026-12-21 00:13Z: 0.94 days, 24 pages (observed source boundary).
- 2026-12-22 00:07Z: 0.99 days, 28 pages (observed source boundary).
- 2026-12-23 00:14Z: 0.99 days, 51 pages (observed source boundary).
Observed later revision after first live capture: n=65 active hours; mean 8.5%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 680 stored snapshots in 168 distinct hours from 2026-12-16 14:28Z to 2026-12-23 13:59Z; latest 867 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 680 stored snapshots in 168 distinct hours from 2026-12-16 14:28Z to 2026-12-23 13:59Z; latest 24 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10052 bars 2026-12-16 14:27Z → 2026-12-23 13:58Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10052 bars 2026-12-16 14:27Z → 2026-12-23 13:58Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10052 bars 2026-12-16 14:27Z → 2026-12-23 13:58Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10052 bars 2026-12-16 14:27Z → 2026-12-23 13:58Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10052 bars 2026-12-16 14:27Z → 2026-12-23 13:58Z; 0 missing minutes inside the span.
- Deribit options schema 2: 680 runs; latest 867 with OI, 115 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 167.
- Hyperliquid sample v2: 680 snapshots; account checks by state ok_btc 16380, ok_flat 103530, ok_other 9290; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 389, ledger ok 1069, twap not_attempted 6, twap ok 5336.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 20 runs in window; latest 2026-12-23 14:16Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-21.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.99 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-23 06:36Z, over 90 minutes before this report.
- history deribit_dvol_1h: 680/680 routine run(s), 2026-12-16 14:28Z → 2026-12-23 13:59Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 680/680 routine run(s), 2026-12-16 14:28Z → 2026-12-23 13:59Z; latest: 4 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 2/680 routine run(s), 2026-12-21 20:59Z → 2026-12-23 03:44Z; latest: 1 rate-limited response(s); absent from the latest run
- snapshot htx: 1/680 routine run(s), 2026-12-22 22:44Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot premium_parts: 4/680 routine run(s), 2026-12-19 16:28Z → 2026-12-19 17:14Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
