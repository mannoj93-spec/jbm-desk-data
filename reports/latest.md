# JBM desk report — 2026-12-22 01:12Z
Window 2026-12-15 01:12Z → 2026-12-22 01:12Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-22 01:12Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-22 00:43Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-22 00:59Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-22 00:43Z | 29 min |
| snapshots | 2026-12-22 00:42Z | 29 min |
| 1-minute prices (BTC perp) | 2026-12-22 00:43Z | 29 min |
| Deribit options | 2026-12-22 00:42Z | 29 min |
| Hyperliquid account sample | 2026-12-22 00:43Z | 29 min |
| Hyperliquid enrichment | 2026-12-22 00:43Z | 29 min |
| OKX insurance fund | 2026-12-21 08:00Z | 1032 min |
| OKX liquidation orders | 2026-12-22 00:32Z | 40 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-22 00:59Z | 12 min |

## 1. Collection health
679 routine runs in window, by trigger: schedule 28, workflow_dispatch 651.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-15 01:12Z → 2026-12-22 01:12Z | `7,22,37,52 * * * *` | 671 | 28 (4%) | 664/669 slot intervals; 2 not yet assessed (after the input cutoff) | 3/679 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-22 00:42Z; report clock 2026-12-22 01:12Z: wall-clock lag 30 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 337.7, p90 494.2, max 1178.0.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 16.0, max 29.6.
Runtime per routine run (s): median 109, p90 118, max 154; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3063, api.hyperliquid.xyz 4 across 679 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 679/679 | ok |
| binance_BTCUSDC | 679/679 | ok |
| binance_BTCUSDT | 679/679 | ok |
| binance_BTCUSD_PERP | 679/679 | ok |
| binance_coinm_prem | 679/679 | ok |
| binance_usdc_prem | 679/679 | ok |
| binance_usdt_prem | 679/679 | ok |
| bingx | 679/679 | ok |
| bitfinex_margin | 679/679 | ok |
| bitget_USDC | 679/679 | ok |
| bitget_USDT | 679/679 | ok |
| cross_binance_ETHUSDT | 679/679 | ok |
| cross_binance_SOLUSDT | 679/679 | ok |
| cross_hl_ETH | 679/679 | ok |
| cross_hl_SOL | 679/679 | ok |
| depth_binance_usdt | 679/679 | ok |
| depth_okx_usdt_swap | 679/679 | ok |
| deribit | 676/679 | ok |
| dydx | 679/679 | ok |
| gate | 679/679 | ok |
| hl_predicted_fundings | 679/679 | ok |
| htx | 679/679 | ok |
| hyperliquid | 679/679 | ok |
| kraken | 679/679 | ok |
| kucoin | 679/679 | ok |
| okx_BTC-USD-SWAP | 679/679 | ok |
| okx_BTC-USDT-SWAP | 679/679 | ok |
| paradex | 679/679 | ok |
| premium_parts | 675/679 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-22 00:00Z | 541 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-22 00:00Z | 541 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-22 00:00Z | 2910 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-22 00:35Z | 34920 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-22 00:00Z | 2908 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-22 00:35Z | 34904 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-21 23:00Z | 2910 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-22 00:35Z | 34920 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-22 00:00Z | 2910 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-22 00:35Z | 34920 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-22 00:00Z | 2910 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-22 00:35Z | 34919 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-21 23:00Z | 2885 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-22 00:00Z | 549 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-21 23:00Z | 5045 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-21 23:00Z | 5045 | 0 | 0 |

## 3. Forced-flow retention and revision
303293 distinct liquidation observations; 94 retained boundary probes.
- 2026-12-18 00:13Z: 1.0 days, 47 pages (observed source boundary).
- 2026-12-19 00:15Z: 0.99 days, 45 pages (observed source boundary).
- 2026-12-20 00:06Z: 0.98 days, 23 pages (observed source boundary).
- 2026-12-21 00:13Z: 0.94 days, 24 pages (observed source boundary).
- 2026-12-22 00:07Z: 0.99 days, 28 pages (observed source boundary).
Observed later revision after first live capture: n=78 active hours; mean 7.9%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 676 stored snapshots in 168 distinct hours from 2026-12-15 01:13Z to 2026-12-22 00:42Z; latest 872 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 679 stored snapshots in 168 distinct hours from 2026-12-15 01:13Z to 2026-12-22 00:42Z; latest 24 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10049 bars 2026-12-15 01:13Z → 2026-12-22 00:41Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10049 bars 2026-12-15 01:13Z → 2026-12-22 00:41Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10049 bars 2026-12-15 01:13Z → 2026-12-22 00:41Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10049 bars 2026-12-15 01:13Z → 2026-12-22 00:41Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10049 bars 2026-12-15 01:13Z → 2026-12-22 00:41Z; 0 missing minutes inside the span.
- Deribit options schema 2: 676 runs; latest 872 with OI, 94 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 679 snapshots; account checks by state ok_btc 16344, ok_flat 103418, ok_other 9248; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 398, ledger ok 1077, twap not_attempted 3, twap ok 5312.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 18 runs in window; latest 2026-12-22 00:59Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-21.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.99 days. This is not a guarantee of future availability.

## 7. Alerts
- history deribit_dvol_1h: 679/679 routine run(s), 2026-12-15 01:13Z → 2026-12-22 00:42Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 676/679 routine run(s), 2026-12-15 01:13Z → 2026-12-22 00:42Z; latest: 5 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 1/679 routine run(s), 2026-12-21 20:59Z; latest: 4 rate-limited response(s); absent from the latest run
- snapshot premium_parts: 4/679 routine run(s), 2026-12-19 16:28Z → 2026-12-19 17:14Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- snapshot deribit: 3/679 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 3/679 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
