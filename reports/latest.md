# JBM desk report — 2026-12-06 21:02Z
Window 2026-11-29 21:02Z → 2026-12-06 21:02Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-06 21:02Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-06 20:45Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-06 20:54Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-06 20:45Z | 18 min |
| snapshots | 2026-12-06 20:44Z | 18 min |
| 1-minute prices (BTC perp) | 2026-12-06 20:45Z | 18 min |
| Deribit options | 2026-12-06 20:44Z | 18 min |
| Hyperliquid account sample | 2026-12-06 20:45Z | 18 min |
| Hyperliquid enrichment | 2026-12-06 20:45Z | 18 min |
| OKX insurance fund | 2026-12-06 08:00Z | 782 min |
| OKX liquidation orders | 2026-12-06 20:44Z | 18 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-06 20:54Z | 9 min |

## 1. Collection health
675 routine runs in window, by trigger: schedule 15, workflow_dispatch 660.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-11-29 21:02Z → 2026-12-06 21:02Z | `7,22,37,52 * * * *` | 671 | 15 (2%) | 669/670 slot intervals; 1 not yet assessed (after the input cutoff) | 1/675 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-06 20:43Z; report clock 2026-12-06 21:02Z: wall-clock lag 19 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 534.2, p90 1136.9, max 1518.2.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.4, max 30.4.
Runtime per routine run (s): median 115, p90 194, max 207; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3050 across 675 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 675/675 | ok |
| binance_BTCUSDC | 675/675 | ok |
| binance_BTCUSDT | 675/675 | ok |
| binance_BTCUSD_PERP | 675/675 | ok |
| binance_coinm_prem | 675/675 | ok |
| binance_usdc_prem | 675/675 | ok |
| binance_usdt_prem | 675/675 | ok |
| bingx | 675/675 | ok |
| bitfinex_margin | 674/675 | ok |
| bitget_USDC | 674/675 | ok |
| bitget_USDT | 674/675 | ok |
| cross_binance_ETHUSDT | 675/675 | ok |
| cross_binance_SOLUSDT | 675/675 | ok |
| cross_hl_ETH | 675/675 | ok |
| cross_hl_SOL | 675/675 | ok |
| depth_binance_usdt | 675/675 | ok |
| depth_okx_usdt_swap | 675/675 | ok |
| deribit | 675/675 | ok |
| dydx | 675/675 | ok |
| gate | 675/675 | ok |
| hl_predicted_fundings | 675/675 | ok |
| htx | 675/675 | ok |
| hyperliquid | 675/675 | ok |
| kraken | 675/675 | ok |
| kucoin | 675/675 | ok |
| okx_BTC-USD-SWAP | 675/675 | ok |
| okx_BTC-USDT-SWAP | 675/675 | ok |
| paradex | 675/675 | ok |
| premium_parts | 675/675 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-06 16:00Z | 495 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-06 16:00Z | 495 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-06 20:00Z | 2546 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-06 20:35Z | 30552 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-06 20:00Z | 2544 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-06 20:35Z | 30536 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-06 19:00Z | 2546 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-06 20:35Z | 30552 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-06 20:00Z | 2546 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-06 20:35Z | 30552 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-06 20:00Z | 2546 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-06 20:35Z | 30551 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-06 19:00Z | 2521 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-06 16:00Z | 503 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-06 19:00Z | 4681 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-06 19:00Z | 4681 | 0 | 0 |

## 3. Forced-flow retention and revision
231747 distinct liquidation observations; 78 retained boundary probes.
- 2026-12-01 00:13Z: 0.97 days, 38 pages (observed source boundary).
- 2026-12-02 00:29Z: 1.0 days, 30 pages (observed source boundary).
- 2026-12-03 00:13Z: 0.98 days, 22 pages (observed source boundary).
- 2026-12-04 12:58Z: 1.0 days, 173 pages (observed source boundary).
- 2026-12-06 05:58Z: 1.0 days, 178 pages (observed source boundary).
Observed later revision after first live capture: n=22 active hours; mean 11.2%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 675 stored snapshots in 168 distinct hours from 2026-11-29 21:17Z to 2026-12-06 20:43Z; latest 1045 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 675 stored snapshots in 168 distinct hours from 2026-11-29 21:17Z to 2026-12-06 20:43Z; latest 28 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10060 bars 2026-11-29 21:03Z → 2026-12-06 20:42Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10060 bars 2026-11-29 21:03Z → 2026-12-06 20:42Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10060 bars 2026-11-29 21:03Z → 2026-12-06 20:42Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10060 bars 2026-11-29 21:03Z → 2026-12-06 20:42Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10060 bars 2026-11-29 21:03Z → 2026-12-06 20:42Z; 0 missing minutes inside the span.
- Deribit options schema 2: 675 runs; latest 1045 with OI, 141 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 675 snapshots; account checks by state ok_btc 14720, ok_flat 104000, ok_other 9530; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 414, ledger ok 1089, twap not_attempted 16, twap ok 5231.
- OKX insurance fund rows: liquidation_balance_deposit 7, regular_update 140.
- Research lab: 10 runs in window; latest 2026-12-06 20:54Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-11-30.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 1.0 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-06 16:56Z, over 90 minutes before this report.
- history deribit_dvol_1h: 675/675 routine run(s), 2026-11-29 21:17Z → 2026-12-06 20:43Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 675/675 routine run(s), 2026-11-29 21:17Z → 2026-12-06 20:43Z; latest: 4 rate-limited response(s)
- liquidations: 237/675 routine run(s), 2026-12-03 09:43Z → 2026-12-06 05:43Z; latest: deadline reached; absent from the latest run
- history binance_openInterestHist_5m: 7/675 routine run(s), 2026-12-05 00:43Z → 2026-12-05 01:58Z; latest: history did not advance despite overdue intervals; absent from the latest run
- snapshot bitfinex_margin: 1/675 routine run(s), 2026-12-02 04:13Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot bitget_USDC: 1/675 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- snapshot bitget_USDT: 1/675 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
