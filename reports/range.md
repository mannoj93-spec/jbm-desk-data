# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-05T20:19:19.659Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-05T20:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261205T1600Z | 2026-12-05T16:25:00Z → 2026-12-05T20:25:00Z | 2026-12-05T20:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261205T1600Z | 2026-12-05T16:25:00Z → 2026-12-06T16:25:00Z | 2026-12-05T21:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261205T1600Z | 2026-12-05T16:25:00Z → 2026-12-08T16:25:00Z | 2026-12-05T21:15:00Z | eligible and current |

Current decision 2026-12-05T20:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 424; outcomes: failed 36, missing 5, registered-pending 18, scored 361, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 378 | 0.41756 | 0.50436 | 17.2% | -0.0868 | -0.03911 | 219/0/159 | 77% / 75% | 1.2448 / 1.4449 | 9 | unavailable: 9 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 4h windows, one per 4H decision; actual registered [start, end) windows: 82 of 378 overlap another, largest disjoint subset 337 |
| 24h | 373 | 0.38773 | 0.45049 | 13.9% | -0.06276 | -0.03973 | 215/0/158 | 79% / 74% | 1.1135 / 1.3042 | 8 | unavailable: 8 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 24h windows, one per 4H decision; actual registered [start, end) windows: 373 of 373 overlap another, largest disjoint subset 63 |
| 72h | 361 | 0.34146 | 0.37748 | 9.5% | -0.03602 | -0.04028 | 219/0/142 | 78% / 82% | 1.0368 / 1.193 | 8 | unavailable: 8 complete block(s) of 42 decisions; rc1d-eval-1 (2026-09-30) needs 10 | 72h windows, one per 4H decision; actual registered [start, end) windows: 361 of 361 overlap another, largest disjoint subset 21 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 378 | 0 |
| 24h | 7 | 0 | 0 | 0 | 373 | 0 |
| 72h | 19 | 0 | 0 | 0 | 361 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-02T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-03T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-04T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-05T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-05T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-05T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-05T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-05T16:00:00Z | registered-pending | eligible; 0/3 scored |
