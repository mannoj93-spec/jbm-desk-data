# DIR1 input shadow

**DIR1 stays prepared. Nothing here registers, scores or publishes a forecast.** This folder holds the diagnosis of why DIR1's
inputs are not there at the hour, and the design, rehearsal and activation checklist of an isolated capture that would supply
them. Written Dec 22 2026 (repo 2.34.0).

## Finding

In the latest complete seven days (Dec 15 to 21 2026, 168 hourly decisions) 6 were eligible: historical replay, reproduced with
`scripts/dir1_shadow.py --end 2026-12-22T00:00:00Z --hours 168` and, row by row, with `research_tools/dir1_coverage.py`
(`coverage-2026-12-21/`: one line per decision, and the summary). Median selected input age: flow window 1,020 s, depth 1,814 s,
open interest 1,200 s, against a limit of 900 s. The pause rule (more than 20% unavailable in a rolling 24 hours) is breached in
145 of 145 windows.

**The binding cause is the collector's clock, not the data source.** A collector run takes its snapshot just before the hour and
its prices just after it, so at the hour the newest closed bars on file come from the run before. Checkout grew from about 16 s
(Oct 7) to 80 s (Dec 16) as the repository grew, and that slid the price fetch across the hour around Nov 9:

| week from | eligible of 168 | | week from | eligible of 168 |
|---|---|---|---|---|
| Sep 28 | 70 | | Nov 9 | 2 |
| Oct 5 | 125 | | Nov 16 | 3 |
| Oct 12 | 81 | | Nov 23 | 3 |
| Oct 19 | 50 | | Nov 30 | 2 |
| Oct 26 | 8 | | Dec 7 | 1 |
| Nov 2 | 8 | | Dec 14 | 5 |

Causes, each counted alone (they overlap; the sets are in the summary): open-interest lag 148, no depth inside the flow window
because it fell between two runs 128, prices written after the decision 117, depth choice 34, the whole run after the decision 31.

**Depth.** The newest depth was admissible at the decision in 168 of 168 hours, median 22 s old. It was not used because the
panel takes the depth nearest the flow window, and the flow window is itself stale: the newest depth is aligned with it in 40
hours and is the one chosen in 3. Choosing the newest depth instead would have fixed about 13 hours and would pair a fresh book
with old flow. The rule stays.

**Other clocks.** Deciding at :15, :30 or :45 instead of :00 gives 3, 6 and 8 of 168. No offset helps, and none was compared on
returns.

**One row, end to end: Dec 18 2026, 15:00Z.** Flow window 14:29 to 14:44 (bars available 14:45, 960 s old). The depth nearest
its midpoint was measured 14:29, 1,814 s old. A newer depth, measured 14:44:58 and available 14:44:59, was 901 s old. The
open-interest pair was 13:40 and 14:40, 1,200 s old. The run that would have refreshed all three wrote its prices 71 s after the
decision. Excluded: `flow_per_depth: stale-depth`; open interest and flow were also past 900 s.

## The capture (`research_tools/dir1_capture.py`)

Three public requests on a clock set back from the decision T: the book at T-150 s, the closed minute bars and the open-interest
history at T-117 s; the flow window ends at T-120 s. It writes one hashed file per decision to the branch `dir1-shadow-data` and
reads it back; the read-back is the first durable availability. The 900 s limit, the 15-minute grid, `panel-1.1.0` and DIR1's
protocol are unchanged. A late start, a failed source or a refused push is a recorded miss. Two attempts per source, and a 429 or
418 ends that source for the hour. The production collector, its lock and `main` are not touched.

Moving the collector was rejected: it would change the inputs of every running study. If the capture's own coverage fails, the
next candidate is a separately versioned protocol with an earlier information cutoff, not a longer age limit.

## Evidence so far

| | baseline (production store) | candidate (capture) |
|---|---|---|
| class | historical replay, Dec 15 to 21 | shadow rehearsal, run from a cloud workspace, not from GitHub, no push |
| opportunities | 168 hourly | 4 (one full hour, three quarter-hours that only exercise the clock) |
| eligible | 6 | 4 |
| input ages (flow and depth / open interest) | 1,020 and 1,814 s / 1,200 s, medians | 300 and 149 s / 300 s |
| everything stored before the decision by | negative: 117 of 168 landed after it | 116 s |
| durable availability | read from commits | **pending**: only a pushed run on GitHub can measure it |

Four slots show that the mechanism works, not what its coverage will be (`rehearsal-2026-12-22.json`).

GitHub's own time is unmeasured for this job. For the collector, a commit lands a median 11.7 s after its observation, 17.9 s at
most (399 runs), and a push has to fit in the 117 s left after the last capture.

## Statistical arm

No trained artifact existed in the repository. `statistical-candidate.json` is the first: a logistic model on the three required
features, built by `research_tools/dir1_artifact.py` with its training cutoff (Dec 15 2026), rows, transform and hashes recorded,
and rebuilt bit for bit from the same data. Its status is **candidate: not frozen, not registered, not evaluated**. No accuracy
was computed. It is trained on 4,345 overlapping rows, which is not a count of independent observations. The deterministic
baseline stays a separate arm and the frontier-model arm stays optional.

## Activation checklist (operator)

1. Merge the pull request. Nothing starts: the workflow is dispatch-only and the recovery hook does nothing without the variable.
2. Set the repository variable `DIR1_SHADOW` to `on` (Settings, Secrets and variables, Actions, Variables). The existing timer
   then starts one run per hour from its minute-42 arrival (minute 57 is too late and starts nothing). No new timer, no new
   credential.
3. First hour: one run of `DIR1 input shadow`, one file on `dir1-shadow-data`, `state: captured`, durable read-back before T.
4. 24 hours: `python3 -m research_tools.dir1_coverage --end <hour> --hours 24 --slots <checkout of the branch>`: 24 of 24 slots
   listed, misses included; more than 20% missed or unavailable means pause and diagnose.
5. Seven days: 168 consecutive slots, every rolling 24 hours at or under 20%, every day shown. Only then is a registration
   recommendation written, and it is a new decision for the operator.

**Rollback:** set `DIR1_SHADOW` to `off`. The branch can stay or be deleted; nothing reads it.
