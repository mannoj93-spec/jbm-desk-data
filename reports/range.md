# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-09T20:02:59.273Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-09T20:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261209T1600Z | 2026-12-09T16:25:00Z → 2026-12-09T20:25:00Z | 2026-12-09T20:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261209T1600Z | 2026-12-09T16:25:00Z → 2026-12-10T16:25:00Z | 2026-12-09T21:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261209T1600Z | 2026-12-09T16:25:00Z → 2026-12-12T16:25:00Z | 2026-12-09T21:15:00Z | eligible and current |

Current decision 2026-12-09T20:00:00Z: not-started (no run has recorded anything for this decision yet). Due production decisions: 448; outcomes: failed 36, missing 5, registered-pending 18, scored 385, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 402 | 0.40938 | 0.49513 | 17.3% | -0.08575 | -0.0411 | 233/0/169 | 78% / 76% | 1.2448 / 1.445 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 4h windows, one per 4H decision; actual registered [start, end) windows: 86 of 402 overlap another, largest disjoint subset 359 |
| 24h | 397 | 0.39083 | 0.45183 | 13.5% | -0.061 | -0.03973 | 231/0/166 | 78% / 74% | 1.1137 / 1.3045 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 24h windows, one per 4H decision; actual registered [start, end) windows: 397 of 397 overlap another, largest disjoint subset 67 |
| 72h | 385 | 0.37006 | 0.39983 | 7.4% | -0.02977 | -0.03913 | 227/0/158 | 76% / 80% | 1.0367 / 1.1931 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 72h windows, one per 4H decision; actual registered [start, end) windows: 385 of 385 overlap another, largest disjoint subset 22 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 1 | 0 | 0 | 0 | 402 | 0 |
| 24h | 6 | 0 | 0 | 0 | 397 | 0 |
| 72h | 18 | 0 | 0 | 0 | 385 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-06T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-07T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-08T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-09T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-09T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-09T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-09T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-09T16:00:00Z | registered-pending | eligible; 0/3 scored |
