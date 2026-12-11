# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-11T08:18:03.851Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-11T08:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261211T0400Z | 2026-12-11T04:25:00Z → 2026-12-11T08:25:00Z | 2026-12-11T08:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261211T0400Z | 2026-12-11T04:25:00Z → 2026-12-12T04:25:00Z | 2026-12-11T09:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261211T0400Z | 2026-12-11T04:25:00Z → 2026-12-14T04:25:00Z | 2026-12-11T09:15:00Z | eligible and current |

Current decision 2026-12-11T08:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 457; outcomes: failed 36, missing 5, registered-pending 18, scored 394, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 411 | 0.40852 | 0.49519 | 17.5% | -0.08667 | -0.0494 | 240/0/171 | 79% / 76% | 1.2449 / 1.4451 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 4h windows, one per 4H decision; actual registered [start, end) windows: 86 of 411 overlap another, largest disjoint subset 368 |
| 24h | 406 | 0.38561 | 0.44739 | 13.8% | -0.06178 | -0.04213 | 238/0/168 | 78% / 75% | 1.1137 / 1.3047 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 24h windows, one per 4H decision; actual registered [start, end) windows: 406 of 406 overlap another, largest disjoint subset 68 |
| 72h | 394 | 0.36578 | 0.39206 | 6.7% | -0.02628 | -0.03188 | 227/0/167 | 77% / 80% | 1.0367 / 1.1932 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 72h windows, one per 4H decision; actual registered [start, end) windows: 394 of 394 overlap another, largest disjoint subset 23 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 411 | 0 |
| 24h | 7 | 0 | 0 | 0 | 406 | 0 |
| 72h | 19 | 0 | 0 | 0 | 394 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-08T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-09T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-10T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-10T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-10T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-10T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-10T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-10T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-11T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-11T04:00:00Z | registered-pending | eligible; 0/3 scored |
