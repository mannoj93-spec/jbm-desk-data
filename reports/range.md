# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-25T12:03:04.203Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-25T12:30:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261225T0800Z | 2026-12-25T08:30:00Z → 2026-12-25T12:30:00Z | 2026-12-25T12:30:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261225T0800Z | 2026-12-25T08:30:00Z → 2026-12-26T08:30:00Z | 2026-12-25T13:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261225T0800Z | 2026-12-25T08:30:00Z → 2026-12-28T08:30:00Z | 2026-12-25T13:15:00Z | eligible and current |

Current decision 2026-12-25T12:00:00Z: not-started (no run has recorded anything for this decision yet). Due production decisions: 542; outcomes: failed 36, missing 5, registered-pending 18, scored 479, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 496 | 0.40437 | 0.49001 | 17.5% | -0.08564 | -0.05198 | 294/0/202 | 79% / 77% | 1.2451 / 1.4453 | 11 | [-0.13094, -0.04989] | 4h windows, one per 4H decision; actual registered [start, end) windows: 112 of 496 overlap another, largest disjoint subset 440 |
| 24h | 491 | 0.36747 | 0.44396 | 17.2% | -0.07649 | -0.05311 | 304/0/187 | 80% / 76% | 1.1142 / 1.3054 | 11 | [-0.13182, -0.02403] | 24h windows, one per 4H decision; actual registered [start, end) windows: 491 of 491 overlap another, largest disjoint subset 82 |
| 72h | 479 | 0.33221 | 0.36258 | 8.4% | -0.03037 | -0.03106 | 271/0/208 | 81% / 81% | 1.0366 / 1.1935 | 11 | [-0.06228, 0.0039] | 72h windows, one per 4H decision; actual registered [start, end) windows: 479 of 479 overlap another, largest disjoint subset 28 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 1 | 0 | 0 | 0 | 496 | 0 |
| 24h | 6 | 0 | 0 | 0 | 491 | 0 |
| 72h | 18 | 0 | 0 | 0 | 479 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-22T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-25T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-25T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-25T08:00:00Z | registered-pending | eligible; 0/3 scored |
