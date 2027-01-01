# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2027-01-01T12:19:22.105Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2027-01-01T12:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20270101T0800Z | 2027-01-01T08:25:00Z → 2027-01-01T12:25:00Z | 2027-01-01T12:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20270101T0800Z | 2027-01-01T08:25:00Z → 2027-01-02T08:25:00Z | 2027-01-01T13:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20270101T0800Z | 2027-01-01T08:25:00Z → 2027-01-04T08:25:00Z | 2027-01-01T13:15:00Z | eligible and current |

Current decision 2027-01-01T12:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 584; outcomes: failed 36, missing 5, registered-pending 18, scored 521, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 538 | 0.4013 | 0.48078 | 16.5% | -0.07948 | -0.04201 | 315/0/223 | 80% / 78% | 1.2451 / 1.4454 | 12 | [-0.12298, -0.04151] | 4h windows, one per 4H decision; actual registered [start, end) windows: 138 of 538 overlap another, largest disjoint subset 470 |
| 24h | 533 | 0.36201 | 0.4396 | 17.6% | -0.0776 | -0.05119 | 330/0/203 | 81% / 77% | 1.1144 / 1.3057 | 12 | [-0.12568, -0.02859] | 24h windows, one per 4H decision; actual registered [start, end) windows: 533 of 533 overlap another, largest disjoint subset 89 |
| 72h | 521 | 0.31944 | 0.36562 | 12.6% | -0.04618 | -0.04028 | 309/0/212 | 82% / 81% | 1.0366 / 1.1937 | 12 | [-0.074, -0.00217] | 72h windows, one per 4H decision; actual registered [start, end) windows: 521 of 521 overlap another, largest disjoint subset 30 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 538 | 0 |
| 24h | 7 | 0 | 0 | 0 | 533 | 0 |
| 72h | 19 | 0 | 0 | 0 | 521 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-29T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-31T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-31T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-31T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2027-01-01T08:00:00Z | registered-pending | eligible; 0/3 scored |
