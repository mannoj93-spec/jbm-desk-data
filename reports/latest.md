# JBM desk report — 2026-12-27 14:09Z
Window 2026-12-20 14:09Z → 2026-12-27 14:09Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-27 14:09Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-27 13:46Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-27 13:55Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-27 13:46Z | 24 min |
| snapshots | 2026-12-27 13:45Z | 25 min |
| 1-minute prices (BTC perp) | 2026-12-27 13:46Z | 24 min |
| Deribit options | 2026-12-27 13:45Z | 25 min |
| Hyperliquid account sample | 2026-12-27 13:46Z | 24 min |
| Hyperliquid enrichment | 2026-12-27 13:46Z | 24 min |
| OKX insurance fund | 2026-12-27 08:00Z | 369 min |
| OKX liquidation orders | 2026-12-27 13:44Z | 25 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-27 13:55Z | 14 min |

## 1. Collection health
668 routine runs in window, by trigger: schedule 30, workflow_dispatch 638.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-20 14:09Z → 2026-12-27 14:09Z | `7,22,37,52 * * * *` | 670 | 30 (4%) | 660/669 slot intervals; 2 not yet assessed (after the input cutoff) | 3/668 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-27 13:44Z; report clock 2026-12-27 14:09Z: wall-clock lag 26 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 345.4, p90 461.0, max 579.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 18.6, max 42.6.
Runtime per routine run (s): median 107, p90 116, max 148; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3064, api.hyperliquid.xyz 14 across 668 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 668/668 | ok |
| binance_BTCUSDC | 668/668 | ok |
| binance_BTCUSDT | 668/668 | ok |
| binance_BTCUSD_PERP | 668/668 | ok |
| binance_coinm_prem | 668/668 | ok |
| binance_usdc_prem | 668/668 | ok |
| binance_usdt_prem | 668/668 | ok |
| bingx | 668/668 | ok |
| bitfinex_margin | 668/668 | ok |
| bitget_USDC | 668/668 | ok |
| bitget_USDT | 668/668 | ok |
| cross_binance_ETHUSDT | 668/668 | ok |
| cross_binance_SOLUSDT | 668/668 | ok |
| cross_hl_ETH | 667/668 | RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run |
| cross_hl_SOL | 667/668 | RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run |
| depth_binance_usdt | 668/668 | ok |
| depth_okx_usdt_swap | 668/668 | ok |
| deribit | 668/668 | ok |
| dydx | 668/668 | ok |
| gate | 668/668 | ok |
| hl_predicted_fundings | 668/668 | ok |
| htx | 666/668 | ok |
| hyperliquid | 667/668 | RuntimeError: HTTP 429; deadline reached |
| kraken | 668/668 | ok |
| kucoin | 668/668 | ok |
| okx_BTC-USD-SWAP | 668/668 | ok |
| okx_BTC-USDT-SWAP | 668/668 | ok |
| paradex | 668/668 | ok |
| premium_parts | 668/668 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-27 08:00Z | 557 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-27 08:00Z | 557 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-27 13:00Z | 3043 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-27 13:35Z | 36516 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-27 13:00Z | 3041 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-27 13:35Z | 36500 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-27 12:00Z | 3043 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-27 13:35Z | 36516 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-27 13:00Z | 3043 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-27 13:35Z | 36516 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-27 13:00Z | 3043 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-27 13:35Z | 36515 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-27 12:00Z | 3018 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-27 08:00Z | 565 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-27 12:00Z | 5178 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-27 12:00Z | 5178 | 0 | 0 |

## 3. Forced-flow retention and revision
321043 distinct liquidation observations; 99 retained boundary probes.
- 2026-12-23 00:14Z: 0.99 days, 51 pages (observed source boundary).
- 2026-12-24 00:12Z: 1.0 days, 28 pages (observed source boundary).
- 2026-12-25 00:13Z: 0.97 days, 44 pages (observed source boundary).
- 2026-12-26 00:17Z: 0.98 days, 28 pages (observed source boundary).
- 2026-12-27 00:15Z: 0.99 days, 18 pages (observed source boundary).
Observed later revision after first live capture: n=64 active hours; mean 9.2%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 668 stored snapshots in 168 distinct hours from 2026-12-20 14:14Z to 2026-12-27 13:44Z; latest 775 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 668 stored snapshots in 168 distinct hours from 2026-12-20 14:14Z to 2026-12-27 13:44Z; latest 27 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10054 bars 2026-12-20 14:10Z → 2026-12-27 13:43Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10054 bars 2026-12-20 14:10Z → 2026-12-27 13:43Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10054 bars 2026-12-20 14:10Z → 2026-12-27 13:43Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10054 bars 2026-12-20 14:10Z → 2026-12-27 13:43Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10054 bars 2026-12-20 14:10Z → 2026-12-27 13:43Z; 0 missing minutes inside the span.
- Deribit options schema 2: 668 runs; latest 775 with OI, 169 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 668 snapshots; account checks by state ok_btc 15670, ok_flat 102157, ok_other 9093; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 336, ledger ok 1004, twap not_attempted 5, twap ok 5335.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 19 runs in window; latest 2026-12-27 13:55Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-21.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.99 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-27 09:24Z, over 90 minutes before this report.
- history deribit_dvol_1h: 668/668 routine run(s), 2026-12-20 14:14Z → 2026-12-27 13:44Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 668/668 routine run(s), 2026-12-20 14:14Z → 2026-12-27 13:44Z; latest: 4 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 3/668 routine run(s), 2026-12-21 20:59Z → 2026-12-27 13:44Z; latest: 9 rate-limited response(s)
- snapshot hyperliquid: 1/668 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: HTTP 429; deadline reached
- snapshot cross_hl_ETH: 1/668 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run
- snapshot cross_hl_SOL: 1/668 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run
- snapshot htx: 2/668 routine run(s), 2026-12-22 22:44Z → 2026-12-24 16:58Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- Latest cross_hl_ETH snapshot unavailable: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run
- Latest cross_hl_SOL snapshot unavailable: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run
- Latest hyperliquid snapshot unavailable: RuntimeError: HTTP 429; deadline reached
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
