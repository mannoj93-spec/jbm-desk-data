# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2027-01-02T00:20:14.762Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2027-01-02T00:30:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20270101T2000Z | 2027-01-01T20:30:00Z → 2027-01-02T00:30:00Z | 2027-01-02T00:30:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20270101T2000Z | 2027-01-01T20:30:00Z → 2027-01-02T20:30:00Z | 2027-01-02T01:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20270101T2000Z | 2027-01-01T20:30:00Z → 2027-01-04T20:30:00Z | 2027-01-02T01:15:00Z | eligible and current |

Current decision 2027-01-02T00:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 587; outcomes: failed 36, missing 5, registered-pending 18, scored 524, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 541 | 0.40239 | 0.48132 | 16.4% | -0.07893 | -0.04138 | 316/0/225 | 80% / 78% | 1.2451 / 1.4454 | 12 | [-0.12178, -0.04261] | 4h windows, one per 4H decision; actual registered [start, end) windows: 138 of 541 overlap another, largest disjoint subset 473 |
| 24h | 536 | 0.36285 | 0.43957 | 17.4% | -0.07672 | -0.05104 | 331/0/205 | 80% / 77% | 1.1144 / 1.3058 | 12 | [-0.12571, -0.02688] | 24h windows, one per 4H decision; actual registered [start, end) windows: 536 of 536 overlap another, largest disjoint subset 89 |
| 72h | 524 | 0.31784 | 0.36365 | 12.6% | -0.04581 | -0.03962 | 310/0/214 | 82% / 81% | 1.0366 / 1.1937 | 12 | [-0.07618, -0.00382] | 72h windows, one per 4H decision; actual registered [start, end) windows: 524 of 524 overlap another, largest disjoint subset 30 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 541 | 0 |
| 24h | 7 | 0 | 0 | 0 | 536 | 0 |
| 72h | 19 | 0 | 0 | 0 | 524 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-30T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2027-01-01T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T20:00:00Z | registered-pending | eligible; 0/3 scored |
