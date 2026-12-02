# JBM desk report — 2026-12-02 03:36Z
Window 2026-11-25 03:36Z → 2026-12-02 03:36Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-02 03:36Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-02 03:15Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-02 03:27Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-02 03:15Z | 21 min |
| snapshots | 2026-12-02 03:14Z | 22 min |
| 1-minute prices (BTC perp) | 2026-12-02 03:15Z | 21 min |
| Deribit options | 2026-12-02 03:14Z | 22 min |
| Hyperliquid account sample | 2026-12-02 03:15Z | 21 min |
| Hyperliquid enrichment | 2026-12-02 03:15Z | 21 min |
| OKX insurance fund | 2026-12-01 08:00Z | 1176 min |
| OKX liquidation orders | 2026-12-02 02:59Z | 37 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-02 03:27Z | 10 min |

## 1. Collection health
673 routine runs in window, by trigger: schedule 19, workflow_dispatch 654.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-11-25 03:36Z → 2026-12-02 03:36Z | `7,22,37,52 * * * *` | 671 | 19 (3%) | 669/670 slot intervals; 1 not yet assessed (after the input cutoff) | 3/673 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-02 03:13Z; report clock 2026-12-02 03:36Z: wall-clock lag 23 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 505.0, p90 656.4, max 1124.0.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.5, max 30.4.
Runtime per routine run (s): median 106, p90 118, max 157; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3038, api.hyperliquid.xyz 7 across 673 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 1.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 673/673 | ok |
| binance_BTCUSDC | 673/673 | ok |
| binance_BTCUSDT | 673/673 | ok |
| binance_BTCUSD_PERP | 673/673 | ok |
| binance_coinm_prem | 673/673 | ok |
| binance_usdc_prem | 673/673 | ok |
| binance_usdt_prem | 673/673 | ok |
| bingx | 673/673 | ok |
| bitfinex_margin | 673/673 | ok |
| bitget_USDC | 672/673 | ok |
| bitget_USDT | 672/673 | ok |
| cross_binance_ETHUSDT | 673/673 | ok |
| cross_binance_SOLUSDT | 673/673 | ok |
| cross_hl_ETH | 673/673 | ok |
| cross_hl_SOL | 673/673 | ok |
| depth_binance_usdt | 673/673 | ok |
| depth_okx_usdt_swap | 673/673 | ok |
| deribit | 671/673 | ok |
| dydx | 673/673 | ok |
| gate | 673/673 | ok |
| hl_predicted_fundings | 673/673 | ok |
| htx | 673/673 | ok |
| hyperliquid | 673/673 | ok |
| kraken | 673/673 | ok |
| kucoin | 673/673 | ok |
| okx_BTC-USD-SWAP | 673/673 | ok |
| okx_BTC-USDT-SWAP | 673/673 | ok |
| paradex | 673/673 | ok |
| premium_parts | 672/673 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-02 00:00Z | 481 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-02 00:00Z | 481 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-02 03:00Z | 2433 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-02 03:05Z | 29190 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-02 03:00Z | 2431 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-02 03:05Z | 29174 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-02 02:00Z | 2433 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-02 03:05Z | 29190 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-02 03:00Z | 2433 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-02 03:05Z | 29190 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-02 03:00Z | 2433 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-02 03:05Z | 29189 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-02 02:00Z | 2408 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-02 00:00Z | 489 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-02 02:00Z | 4568 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-02 02:00Z | 4568 | 0 | 0 |

## 3. Forced-flow retention and revision
174400 distinct liquidation observations; 75 retained boundary probes.
- 2026-11-28 00:00Z: 1.0 days, 36 pages (observed source boundary).
- 2026-11-29 00:13Z: 0.96 days, 12 pages (observed source boundary).
- 2026-11-30 00:13Z: 0.95 days, 27 pages (observed source boundary).
- 2026-12-01 00:13Z: 0.97 days, 38 pages (observed source boundary).
- 2026-12-02 00:29Z: 1.0 days, 30 pages (observed source boundary).
Observed later revision after first live capture: n=44 active hours; mean 12.3%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 671 stored snapshots in 169 distinct hours from 2026-11-25 03:43Z to 2026-12-02 03:13Z; latest 785 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 673 stored snapshots in 169 distinct hours from 2026-11-25 03:43Z to 2026-12-02 03:13Z; latest 21 BTC positions in top 190; 1 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10056 bars 2026-11-25 03:37Z → 2026-12-02 03:12Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10056 bars 2026-11-25 03:37Z → 2026-12-02 03:12Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10056 bars 2026-11-25 03:37Z → 2026-12-02 03:12Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10056 bars 2026-11-25 03:37Z → 2026-12-02 03:12Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10056 bars 2026-11-25 03:37Z → 2026-12-02 03:12Z; 0 missing minutes inside the span.
- Deribit options schema 2: 671 runs; latest 785 with OI, 139 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 673 snapshots; account checks by state failed 1, ok_btc 13867, ok_flat 104050, ok_other 9952; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 336, ledger ok 1009, twap not_attempted 12, twap ok 5373.
- OKX insurance fund rows: liquidation_balance_deposit 7, regular_update 597.
- Research lab: 13 runs in window; latest 2026-12-02 03:27Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-11-30.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 1.0 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-01 23:38Z, over 90 minutes before this report.
- history deribit_dvol_1h: 673/673 routine run(s), 2026-11-25 03:43Z → 2026-12-02 03:13Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 670/673 routine run(s), 2026-11-25 03:43Z → 2026-12-02 03:13Z; latest: 5 rate-limited response(s)
- snapshot bitget_USDC: 1/673 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- snapshot bitget_USDT: 1/673 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot premium_parts: 1/673 routine run(s), 2026-11-28 04:13Z; latest: RuntimeError: deadline reached; absent from the latest run
- forward book hl_positions: 1/673 routine run(s), 2026-11-27 17:13Z; latest: degraded: 1/190 accounts failed, malformed or not attempted; absent from the latest run
- rate limit api.hyperliquid.xyz: 1/673 routine run(s), 2026-11-27 17:13Z; latest: 7 rate-limited response(s); absent from the latest run
- snapshot deribit: 2/673 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 2/673 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
