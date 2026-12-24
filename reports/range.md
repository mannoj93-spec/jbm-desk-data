# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-24T20:19:58.995Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-24T20:30:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261224T1600Z | 2026-12-24T16:30:00Z → 2026-12-24T20:30:00Z | 2026-12-24T20:30:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261224T1600Z | 2026-12-24T16:30:00Z → 2026-12-25T16:30:00Z | 2026-12-24T21:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261224T1600Z | 2026-12-24T16:30:00Z → 2026-12-27T16:30:00Z | 2026-12-24T21:15:00Z | eligible and current |

Current decision 2026-12-24T20:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 538; outcomes: failed 36, missing 5, registered-pending 18, scored 475, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 492 | 0.40431 | 0.49054 | 17.6% | -0.08623 | -0.05198 | 292/0/200 | 80% / 77% | 1.2451 / 1.4453 | 11 | [-0.13242, -0.04952] | 4h windows, one per 4H decision; actual registered [start, end) windows: 110 of 492 overlap another, largest disjoint subset 437 |
| 24h | 487 | 0.36875 | 0.44615 | 17.3% | -0.07739 | -0.05395 | 302/0/185 | 80% / 76% | 1.1142 / 1.3054 | 11 | [-0.13229, -0.02585] | 24h windows, one per 4H decision; actual registered [start, end) windows: 487 of 487 overlap another, largest disjoint subset 81 |
| 72h | 475 | 0.33303 | 0.36529 | 8.8% | -0.03226 | -0.03462 | 271/0/204 | 81% / 81% | 1.0366 / 1.1935 | 11 | [-0.06204, 0.00552] | 72h windows, one per 4H decision; actual registered [start, end) windows: 475 of 475 overlap another, largest disjoint subset 27 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 492 | 0 |
| 24h | 7 | 0 | 0 | 0 | 487 | 0 |
| 72h | 19 | 0 | 0 | 0 | 475 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-21T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-24T16:00:00Z | registered-pending | eligible; 0/3 scored |
