# JBM desk report — 2026-12-28 07:09Z
Window 2026-12-21 07:09Z → 2026-12-28 07:09Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-28 07:09Z by report-2.6.2-2026-10-19 (weekly report; desk range forecasts are scored hourly by range-score.yml and only summarised here). Input cutoff: 2026-12-28 06:54Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-27 22:38Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-28 06:54Z | 16 min |
| snapshots | 2026-12-28 06:53Z | 16 min |
| 1-minute prices (BTC perp) | 2026-12-28 06:54Z | 16 min |
| Deribit options | 2026-12-28 06:53Z | 16 min |
| Hyperliquid account sample | 2026-12-28 06:54Z | 16 min |
| Hyperliquid enrichment | 2026-12-28 06:54Z | 16 min |
| OKX insurance fund | 2026-12-27 08:00Z | 1389 min |
| OKX liquidation orders | 2026-12-28 06:44Z | 25 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-27 22:38Z | 511 min |

## 1. Collection health
671 routine runs in window, by trigger: schedule 30, workflow_dispatch 641.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-21 07:09Z → 2026-12-28 07:09Z | `7,22,37,52 * * * *` | 670 | 30 (4%) | 664/670 slot intervals; 1 not yet assessed (after the input cutoff) | 3/671 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-28 06:52Z; report clock 2026-12-28 07:09Z: wall-clock lag 17 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 354.9, p90 461.0, max 579.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 18.5, max 42.6.
Runtime per routine run (s): median 107, p90 116, max 148; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3077, api.hyperliquid.xyz 14 across 671 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 671/671 | ok |
| binance_BTCUSDC | 671/671 | ok |
| binance_BTCUSDT | 671/671 | ok |
| binance_BTCUSD_PERP | 671/671 | ok |
| binance_coinm_prem | 671/671 | ok |
| binance_usdc_prem | 671/671 | ok |
| binance_usdt_prem | 671/671 | ok |
| bingx | 671/671 | ok |
| bitfinex_margin | 671/671 | ok |
| bitget_USDC | 671/671 | ok |
| bitget_USDT | 671/671 | ok |
| cross_binance_ETHUSDT | 671/671 | ok |
| cross_binance_SOLUSDT | 671/671 | ok |
| cross_hl_ETH | 670/671 | ok |
| cross_hl_SOL | 670/671 | ok |
| depth_binance_usdt | 671/671 | ok |
| depth_okx_usdt_swap | 671/671 | ok |
| deribit | 671/671 | ok |
| dydx | 671/671 | ok |
| gate | 671/671 | ok |
| hl_predicted_fundings | 671/671 | ok |
| htx | 669/671 | ok |
| hyperliquid | 670/671 | ok |
| kraken | 671/671 | ok |
| kucoin | 671/671 | ok |
| okx_BTC-USD-SWAP | 671/671 | ok |
| okx_BTC-USDT-SWAP | 671/671 | ok |
| paradex | 671/671 | ok |
| premium_parts | 671/671 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-28 00:00Z | 559 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-28 00:00Z | 559 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-28 06:00Z | 3060 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-28 06:45Z | 36722 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-28 06:00Z | 3058 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-28 06:45Z | 36706 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-28 05:00Z | 3060 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-28 06:45Z | 36722 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-28 06:00Z | 3060 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-28 06:45Z | 36722 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-28 06:00Z | 3060 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-28 06:45Z | 36721 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-28 05:00Z | 3035 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-28 00:00Z | 567 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-28 05:00Z | 5195 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-28 05:00Z | 5195 | 0 | 0 |

## 3. Forced-flow retention and revision
322891 distinct liquidation observations; 100 retained boundary probes.
- 2026-12-24 00:12Z: 1.0 days, 28 pages (observed source boundary).
- 2026-12-25 00:13Z: 0.97 days, 44 pages (observed source boundary).
- 2026-12-26 00:17Z: 0.98 days, 28 pages (observed source boundary).
- 2026-12-27 00:15Z: 0.99 days, 18 pages (observed source boundary).
- 2026-12-28 00:14Z: 1.0 days, 17 pages (observed source boundary).
Observed later revision after first live capture: n=63 active hours; mean 9.4%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 671 stored snapshots in 168 distinct hours from 2026-12-21 07:16Z to 2026-12-28 06:52Z; latest 799 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 671 stored snapshots in 168 distinct hours from 2026-12-21 07:16Z to 2026-12-28 06:52Z; latest 23 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10062 bars 2026-12-21 07:10Z → 2026-12-28 06:51Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10062 bars 2026-12-21 07:10Z → 2026-12-28 06:51Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10062 bars 2026-12-21 07:10Z → 2026-12-28 06:51Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10062 bars 2026-12-21 07:10Z → 2026-12-28 06:51Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10062 bars 2026-12-21 07:10Z → 2026-12-28 06:51Z; 0 missing minutes inside the span.
- Deribit options schema 2: 671 runs; latest 799 with OI, 147 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 671 snapshots; account checks by state ok_btc 15650, ok_flat 102709, ok_other 9131; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 329, ledger ok 1000, twap not_attempted 5, twap ok 5376.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 18 runs in window; latest 2026-12-27 22:38Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Scored: 1606 total; 0 this report. Pending/retryable: 50. Late registrations: 0.

## 5. Pre-registered research tests
Post-registration labels describe timing only. Custom test code can bypass context helpers; leakage, episode independence and causal validity require review.
No research tests completed successfully.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 1.0 days. This is not a guarantee of future availability.

## 7. Alerts
- history deribit_dvol_1h: 671/671 routine run(s), 2026-12-21 07:16Z → 2026-12-28 06:52Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 670/671 routine run(s), 2026-12-21 07:16Z → 2026-12-28 06:52Z; latest: 4 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 3/671 routine run(s), 2026-12-21 20:59Z → 2026-12-27 13:44Z; latest: 9 rate-limited response(s); absent from the latest run
- snapshot hyperliquid: 1/671 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: HTTP 429; deadline reached; absent from the latest run
- snapshot cross_hl_ETH: 1/671 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- snapshot cross_hl_SOL: 1/671 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- snapshot htx: 2/671 routine run(s), 2026-12-22 22:44Z → 2026-12-24 16:58Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
