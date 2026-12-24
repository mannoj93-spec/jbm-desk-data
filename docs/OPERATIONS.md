# Operations and research reference

Detailed operation of the collector, forecasts, scoring, storage and the research lab. Moved here
unchanged from the README in revision 2.13; start at the [README](../README.md). Release history is in
[CHANGELOG.md](../CHANGELOG.md), test and deployment evidence in [VALIDATION.md](../VALIDATION.md).

## Quick start / upgrade

1. Replace the repository's code, `scripts/`, documentation, and `.github/workflows/` with
   this release. Preserve newer live `data/`, `state/`, `registry/`, and `tests/` contents:
   the bundled data is the original snapshot, not a replacement for subsequently collected history.
2. Run locally with Python 3.12:

   ```sh
   python test_fixtures.py
   python -m unittest discover -s regression -v
   python collector.py --register-only
   python report.py --days 7
   ```

   A real registered forecast whose horizon has elapsed requires exchange access for scoring.
   Numerical fixtures and regression tests require no network or credentials.
3. Review changes, commit, and push. The workflows request the repository permissions they
   need. Repository or organization policy must permit Actions to write contents and issues.
4. Run **Collector** (formerly *Hourly collector*) manually without backfill. Check its source errors, latest timestamps,
   and remote commit. Then run **Weekly report**. Live exchange availability and GitHub execution
   must be verified in your repository; local tests do not establish either.
5. If a retained interval is missing, manually run the collector with **backfill** enabled.
   Backfill revisits the source's retained history and skips already stored identities.
   It cannot recover observations the source has already discarded.

Python's standard library is sufficient. There are no exchange keys or trading credentials.
The GitHub workflows use the repository's scoped `GITHUB_TOKEN` for commits and issues.

## Service status and incidents (2.33.0)

`reports/service_status.md` is the one page to read: what has stopped, since when, what it affects, the last verified success
and the next action. It is written by every collector run; `python service_status.py` prints it from any checkout.

| word | meaning |
|---|---|
| stopped | its newest opportunities are failing |
| recovering | its newest opportunity succeeded; older misses are still in the 24 h window and stay missed |
| degraded | it runs, but a share, a deadline or a dependency needs attention |
| unknown | the evidence is missing, malformed, stale or dated ahead. Never read it as healthy |

**Turning notifications on** (operator): Settings > Secrets and variables > Actions > Variables > new variable `SERVICE_NOTIFY` =
`live`. Until then the *Incident notifications* step in the `Collector watchdog` and `Recovery dispatcher` runs prints what it would
do. Live, it opens one issue labelled `desk-incident` per stopped service; GitHub mails and pushes it. Acknowledge with the
label `acknowledged` or a comment starting `ack`. Set the variable to anything else to turn it off.

**What it cannot see.** `watchdog.yml` runs on GitHub's own schedule and reads the external timer's arrivals from GitHub, so a
silent timer is reported without it. GitHub starts few of its scheduled runs (3 to 6 of about 95 slots a day in Dec 2026), so
that can take hours. If neither scheduler starts anything, nothing in this repository can speak: only an outside dead-man
service could, and the operator declined one on Nov 11 2026. The desk's own reads then find the reports stale.

**Certifying a restored service** needs a complete 24-hour window that starts after the restoration:

```sh
python scripts/service_acceptance.py --from 2026-12-22T00:15:00Z --to 2026-12-23T00:15:00Z   # collector, range, PS1, timer
python service_status.py                                                                      # studies: every line ok
```

For the Dec 21 2026 restoration of the market studies the earliest valid review is 2026-12-23T02:15Z (window end plus the
checker's 120-minute evidence cutoff).

## Market-study recovery

Market studies now participate in the external recovery dispatcher and receive an explicit follow-up after
recovered range publication. The independent recovery watch checks deadlines and capture gaps even if the study
job never starts. See [market-study operations](MARKET_STUDIES.md#operational-recovery-and-diagnostics) for exact
operational alert rules, diagnostic outputs, pause behavior and the separation from frozen research criteria.

## Scheduled work

| Workflow | Trigger | Purpose |
|---|---|---|
| Collector (`collect.yml`, formerly *Hourly collector*) | Every 15 minutes at :07, :22, :37, :52 UTC; manual; manual backfill | Preserve history, snapshots, liquidations, forward books and registration records |
| Forecast intake | Owner's forecast issues opened/edited/reopened; manual (the hourly recovery pass was removed in 2.30.10: no forecast was ever submitted by issue) | Validate, freeze, persist, then acknowledge a forecast |
| Weekly report | Monday 00:30 UTC; manual | Coverage, errors, scores of the issue-intake forecasts, research summaries, review candidates (desk range forecasts are scored hourly, below) |
| Collector watchdog | Every 30 minutes at :17 and :47 UTC (native schedule: 4 of 48 starts arrived on Nov 10-11 2026); manual | Fails (so GitHub emails the owner) when the collector is stale or missing, or running but failing, or (2.30.9) when the external timer has not arrived for 45 minutes |
| Research lab (`research.yml`) | Every 6 hours at :41 (00:41 UTC also runs a 60-day reconstruction); manual | Versioned events, outcomes, experiments and evidence cards, `reports/research.md`, `reports/skill_proposals.md`, and the coverage refresh of `reports/latest.md`; computes without the write lock, merges into a fresh checkout and commits through `repo-write` |
| Regression and numerical fixtures | Code/workflow pushes and pull requests; manual | Arithmetic fixtures and offline failure-path regression tests |
| Range forecasts (`range.yml`) | 00:02, 04:02, 08:02, 12:02, 16:02, 20:02 UTC; manual | Desk tests and release drift check, monthly fit validation/refit, one registration batch per 4H close, publication confirmation, `reports/range_status.json` and `reports/range.md`; holds `repo-write` |
| Range scoring (`range-score.yml`) | Hourly at :41 UTC; manual | Scores matured range forecasts (`range_job.py score`), logs attempts in `state/range_scoring.jsonl`, refreshes the status; holds `repo-write` |
| Range monitor (`range-monitor.yml`) | 01:53, 05:53, 09:53, 13:53, 17:53, 21:53 UTC; manual | Read-only: failed or absent runs in the last 12 h, last eligible publication, status freshness, current availability on its own clock, scoring overdue; fails the workflow on any problem |
| Research streams (`research-streams.yml`, 2.20) | After each completed Range forecasts run (`workflow_run`); fallback 00:50, 04:50, … 20:50 UTC; manual | Companion B1 fit/forecast/confirm/score, PS1 decide/confirm/execute (simulated fills on a live quote), reports `companion_b1`, `paper_ps1`, `feasibility`. Writes only `streams/**` and those reports; holds `repo-write` for its whole run (other writers wait meanwhile; logged stage span 15-24 s on its first twelve 2.21 runs). 2.21: every step is logged in `streams/ops/stages-YYYY-MM.jsonl` and a final verdict fails the run when a required stage failed, was skipped or lost its artifact, or the records did not persist. 2.22: stream jobs report a machine-readable outcome and integrity failures fail the run; the verdict re-checks artifact hashes and that the records reached main. PS1 checkpoints C1/C2 are recorded by the operator (`python desk/paper_ps1.py checkpoint C1|C2 "<note>"`). Stop a stream: commit `streams/ps1/terminated.json` (or `streams/rc1d-b1/terminated.json`) with a reason, from GitHub on a phone; history is kept and the stream never restarts under the same protocol. Specification: [RESEARCH_STREAMS.md](RESEARCH_STREAMS.md) |

**Queueing.** Every writing job (collector, backfill, forecast intake, weekly report) holds
`repo-write`, set at job level with `queue: max`: writes are serialized and up to 100 jobs wait
their turn, so intake and report work is not dropped behind collector runs. It is not an
unlimited queue. Scheduled collector runs additionally share a workflow-level group with GitHub's
default queue: one running and at most one pending, a newer pending run replacing the older one.
During an outage or a long backfill, obsolete scheduled runs are therefore cancelled while still
pending instead of piling up; nothing that is running is cancelled, so persistence always
finishes. Manual and backfill runs have their own groups and are never cancelled by the schedule.
Until 2.30.10 an hourly intake recovery pass revisited open forecast issues missed by event delivery or
queueing; it is removed, and a missed issue is reconciled by starting **Forecast intake** manually. A repository owned by an organization needs an explicit authorized-user policy before
phone intake can be used: the default accepts only an individual repository owner's login.

**Time budget of a routine run.** Network work ends 10 minutes into the run
(`COLLECTOR_BUDGET_S=600`), on `time.monotonic()`. Inside it, history series may use 40%,
liquidations 15% and the snapshot 20%; the forward books get the rest, and the Hyperliquid map at
most 5 minutes of it. History and liquidations are checkpointed and recover on the next run;
snapshots cannot be taken later. Inside the snapshot stage each source has its own 15-second cap,
and a venue whose request times out or cannot connect is skipped for the rest of that stage, so one
stalled venue costs only its own books (2.6.1).
The limit covers each whole request: DNS lookup, connection, headers and body. A request still
unfinished at the deadline is abandoned and counted as failed, never accepted late; unreached
work is recorded as such. The collection step is limited to 11 minutes, persistence (commit and
push) to 100 seconds by `scripts/commit_push.sh`, and the job to 14 minutes,
inside the 15-minute slot. Time spent waiting for `repo-write` does not count against the job
limit. Backfill keeps a separate 30-minute budget in a 45-minute job. An abandoned request may
keep its background thread until its socket times out or the process exits; its result is
discarded. A normal routine run takes 1.5–2.5 minutes.

**Health.** `cadence.json` lists every schedule the collector has run under. The weekly report
judges each period against its own cadence, so the hourly period is not counted as missing three
runs in four, and it keeps two figures apart:

- *Scheduled execution*: runs the scheduler started (`trigger: schedule` in the run record)
  against the nominal slots that have passed. Manual runs never count. Starts are counted, not
  matched to slots: GitHub starts scheduled jobs late by an unrecorded amount (minutes is common,
  longer under load) and sometimes drops them, so a start time does not say which slot it served.
  Run records before 2.6 do not record their trigger; for that period the report shows an upper
  bound.
- *Snapshot coverage*: slot intervals that hold at least one stored snapshot, whatever started the
  run. This is the data actually held.

It also reports the actual intervals between runs and between snapshots, runtime percentiles,
runs that reached the budget, and rate-limit incidents by host, and it groups failures by source
(count, first and last run, latest message) so a persistent fault stays visible without burying
everything else. History series keep their native 5-minute and hourly resolution: the run cadence
only changes how often the checkpoints are advanced, and row identities are deduplicated.

**Watchdog timing.** The watchdog runs every 30 minutes and reads the stored run records. It
fails with exit 1 when no run that the schedule could have started is younger than
`WATCHDOG_STALE_MIN` minutes (default 90, six slots; set the repository variable
`WATCHDOG_STALE_MIN` or pass it to a manual run). A recent manual run does not reset this, so a dead
schedule is not hidden by a manual check. It fails with exit 2 when runs are arriving but the
latest scheduled run lost critical data (the Binance share series, or the whole snapshot: no
open-interest book collected), and passes
with warnings when sources failed, books were degraded or requests were rate limited. Ninety
minutes tolerates ordinary scheduling delays and the odd dropped run; a collector that stops is
reported about 90–120 minutes after its last run, plus any delay in starting the watchdog. The
watchdog runs on the same Actions scheduler, so a platform-wide scheduling outage silences both
(observed Oct 3 2026: no scheduled run of any workflow from 11:17:56Z to 13:26:49Z; then, from 13:26:49Z, no scheduled collector run for at least 109 minutes while GitHub delivered only six scheduled runs of other workflows through 15:15Z, the 12:00Z Range forecasts schedule arriving 2 h 57 min late and correctly refusing the stale bar; cause not established). From 2.24 the
watchdog keeps reporting a recovered gap as a warning for a day instead of turning plainly green.

**Native schedule as the secondary trigger (2.30.9; operator decision, Nov 11 2026).** The external timer starts
almost every run (Nov 8-10 2026: 5, 3 and 4 native collector starts a day beside 96-100 automated runs), so a native
silence is no longer an incident. `health.py` stops writing a `collector_gap` row per silence and writes one
`native_schedule_day` summary row per closed UTC day (native starts, automated runs, silences over the limit, longest
silence); rows already recorded stay. Every silence in the 72-hour lookback is still listed in `reports/health.json`.
The watchdog prints one line counting recovered native silences instead of one warning each, and gains a second step,
**Check external timer arrivals**, which fails when no external arrival is on record for more than 45 minutes or the
arrivals cannot be read. Limit that this does not remove: the watchdog itself starts on the native schedule. In the
24 hours to 2026-11-11T15:45Z it ran 4 times of 48 scheduled, with gaps up to 473 minutes, so a silent external
timer is reported when the watchdog next happens to start - hours, not the 90-120 minutes above. The operator
declined an independent alert (a hosted dead-man ping, or the hourly Claude task reading `reports/health.json`) on
Nov 11 2026.

**Timer token expiry (2.30.9).** The fine-grained token behind the external timer expires; a 401 from GitHub then
stops the primary trigger. `docs/acceptance/timer.json` carries `token.expires_utc`, recorded by the operator (the
repository cannot read it). `reports/health.md` shows `expiry not recorded` until it is filled, `expiring` within
30 days, and `expired` after.

**Record integrity (2.30.9).** `health.py` used to skip a line it could not parse. It still skips it, and now counts
it by file under `integrity.malformed_lines` and in `reports/health.md`: malformed is not absent.

**Operational health (2.24).** Every collector run executes `health.py --record` (read-only over all
research and forecast records; never fails the collector). It writes `reports/health.{json,md}` and
appends new rows to `state/incidents.jsonl`, deduplicated, with the event times taken from the records
and `first_recorded_utc` from the check's clock (`recorded_after_end` marks a gap first seen after it
closed). Five questions are kept apart: source (scheduled collector cadence and every silence over the
stale limit, recovered or ongoing; manual runs never close a scheduled gap), decisions (each due range
and PS1 decision's recorded state), coverage (a report's percentage is as of its generation; decisions
due after it are listed separately), availability (the range status on the check's clock) and monitors
(last successful watchdog and range-monitor runs, and the newest scheduled start of any workflow, from
the Actions API). A missed decision stays missed; later runs, backfills and recovered bars never complete
it. The dashboard's Data health view shows these rows on the viewer's clock; a health report older than
90 minutes is itself the sign of silence.

**Recovery dispatcher (repo 2.25; branch-scoped and lineage-carrying 2.26).** From Oct 3 2026 GitHub's scheduler stopped creating most scheduled runs for this
repository (`docs/incidents/2026-10-03-native-schedule.md`: no repository cause found; root cause not established).
`.github/workflows/recovery.yml` runs `recovery.py`, which dispatches, with the workflow token (`actions: write`, no
repository write), only work that is due and that no run has covered:

| Work | Due when | Last dispatch | Why that limit |
|---|---|---|---|
| Collector | latest 15-minute slot ≥ 4 min old, no run since it that can still collect it (2.27) | two per slot | a recovery run yields only when a **critically successful** record already covers its slot, and records a durable yield receipt (`state/recovery_yields.jsonl`) |
| Range forecasts | 8–45 min after a 4H close, no run since the close that succeeded or is still progressing | two per decision | `range_job` refuses a decision older than 1.0 h at its forecast step; 15 min covers runner start, the repo-write queue and preflight/refit |
| Research streams | 3 min after the decision's range run completed (or 50 min after the close if none completed and none is progressing), no progressing streams run since | two per decision, until +75 min | a native range run starts it through `workflow_run`; a recovery range run starts it itself (2.25.1: a token-started run raises no `workflow_run` event, observed Oct 4); PS1 executes within 90 min |
| Range scoring | no successful or progressing run for 70 min | one per hour | hourly schedule + 10 min |

"Progressing" (2.27, `recovery.progressing`): completed successfully, in progress for at most 40 min, or queued/pending
for at most 10 min (20 for scoring). A run that failed, was cancelled, never received a runner or has waited longer no
longer suppresses a dispatch, so dead attempts cannot block recovery; the per-key caps bound retries (no storms), new
pending runs replace older pending ones in a concurrency group, and nothing is ever cancelled or re-run.

Not covered, by design: the research lab, weekly report, dashboard and range monitor (not time-critical; they still
run whenever the native schedule fires) and intake (issue events start it without the scheduler). It is invoked at 12, 27, 42 and 57 minutes past each hour by an **external cron calling the workflow_dispatch API**
(input `trigger=external`); its own schedule is a fallback for when native scheduling recovers. A dispatched run still
runs on GitHub's runners: this restores starts, not independence from GitHub. Nothing late is published: a range
decision past +45 min is left missed, PS1 and companion deadlines are the jobs' own, and every missed decision stays
recorded. Listing failures dispatch nothing; dispatch failures fail the run and are not retried beyond one attempt.

Provenance (`provenance.py`, collector records from collector-2.8): `native-schedule`; `recovery` only when the run was
dispatched with `trigger=recovery` by `github-actions[bot]` (a person typing "recovery" is recorded as `human` with the
declaration kept); `human`; `chained`. The dispatcher passes `origin=<its run id>:<native-schedule | external | human>`
("external" is declared by the caller, whose token is the owner's). Health keeps native and automated apart:
`reports/health.json` `source` is native cadence, `source.service` is automated continuity (native or recovery),
`source.coverage_24h` counts expected slots, runs by source, slot intervals holding an automated stored run and the
longest automated gap; a person's run counts in neither. The watchdog (and the dispatcher's own `service-watch` job,
which runs on the external trigger) fails on a service silence and warns on a native one. `monitors["recovery.yml"]`
is stale after 45 min without a successful dispatcher run.

**Execution stages (repo 2.27, `execution.py`).** Trigger accepted (the run exists), runner assigned (a job has a
runner), steps executed, critical success, persisted, explicit yield: separate facts, unknown without evidence. A run's
creation time or conclusion is not evidence that anything executed (Oct 5 2026: runs created, jobs never assigned a
runner, cancelled, run conclusion "failure"). Health separates data freshness (newest persisted automated critical
success) from activity (newest automated record, any result) and reports the 45-minute acceptance target beside the
stale limit; monitors whose failed run never executed read "could not execute", never "detected a problem". From 2.28 a
monitor's check STEP is read (`execution.check_outcome`): a problem is detected only when the check step ran, failed and
the job carries a finding annotation; setup running with the check skipped or never reached is "failed before checking"
or "check skipped", and an exit-code annotation alone is "check failed" (a crash cannot be excluded). A stale
health report means no newer report was persisted, not necessarily that the scheduler was silent.

**External-timer arrivals (repo 2.28).** `monitors.external_timer` counts external-titled dispatcher runs per
:12/:27/:42/:57 opportunity over 24 h (on time within 90 s, delayed within 10 min, else absent), apart from the native
dispatcher (`monitors["recovery.yml"].native`), execution and persisted success; the dashboard shows it as its own row.
It is arrival evidence only: whether the timer sent a request needs the provider's execution history. Oct 7 2026: two
absent arrivals during GitHub incidents (`docs/incidents/2026-10-07-external-timer-gaps.md`).

**Dependency limitation (repo 2.27).** The external timer, the dispatcher, its service watch, the native schedules and
every job run on GitHub-hosted runners. When GitHub cannot assign runners (incident 3q1yb5m7ltvb, Oct 5 2026 from ~18:55Z),
no trigger restores execution and no workflow-based alert can run; the outage stays in the acceptance record whatever
its cause. **Operator decision (Oct 7 2026): the dependency is accepted** — GitHub runner and API outages are part of the service level, every resulting gap is recorded and counts against its window, and no independent host is run (so E1's second-scale recorder stays undeployed).

Activation (operator, once): (1) create a fine-grained personal access token limited to this repository with
**Actions: Read and write** only (Metadata read is implied), expiry ≤ 1 year; (2) create a cron job at an external
scheduler (recommended: cron-job.org, free) that sends
`POST https://api.github.com/repos/mannoj93-spec/jbm-desk-data/actions/workflows/recovery.yml/dispatches` with headers
`Authorization: Bearer <token>`, `Accept: application/vnd.github+json`, `X-GitHub-Api-Version: 2022-11-28` and body
`{"ref":"main","inputs":{"trigger":"external"}}` at minutes 12, 27, 42, 57 of every hour (UTC), with failure
notifications on; (3) confirm a "Recovery dispatcher" run with event `workflow_dispatch` appears within 15 minutes.
The token can start, re-run or cancel workflow runs in this repository; it cannot change code. Rotate it before expiry.

**Primary scheduling authority (repo 2.26).** The external timer -> recovery dispatcher is the primary trigger for the
time-critical chain; GitHub's native schedules remain enabled as an independent fallback and as the measurement of
GitHub's scheduler. Evidence, ruled-out causes and the revisit condition: `docs/incidents/2026-10-03-native-schedule.md`
("Update 2026-10-05"). The original scheduler root cause is unresolved and is tracked there, apart from service health.

**Lineage (repo 2.26).** Each hop passes the chain's root on: `origin = <root run>:<native-schedule|external|human>[:<parent
run>]`, and each recovery run's title ends "via <origin>" so the Actions run list shows it. A recovery run whose chain a
person started is human-assisted (never counted as automated); a root that cannot be found is unknown.

**Acceptance (infrastructure, stated before observing; acceptance-3.3.0, repo 2.28.3; 3.2.0 in 2.28.2; 3.1.0 in 2.28; 3.0.0 in 2.27).** One window of at least 24 h,
judged after its evidence cutoff (default window end + 120 min). Fetch and keep the evidence, then replay it offline:

    GITHUB_REPOSITORY=mannoj93-spec/jbm-desk-data GH_TOKEN=... python scripts/service_acceptance.py \
        --from <start> --to <end> --save-evidence actions.json [--timer-receipts receipts.json]
    python scripts/service_acceptance.py --from <start> --to <end> --actions-evidence actions.json --commit <sha> \
        [--timer-receipts receipts.json] [--now <iso>]

Clocks kept apart: the window; each decision's deadline (range 75 min, PS1 90 min; a decision counts when its deadline
falls inside the window); the evidence cutoff (3.1.0: repository files are read at the after-commit of the last push to main at
or before it, from GitHub's repository activity API, so later fills, confirmations, records, receipts or scores cannot
repair the window; committer time is never used); durable availability (an output counts only when the push that
added its exact content reached main in time: a collector record within 15 min of its record time, PS1 rows by their
deadlines - an execution only when all six execution rows and its state-journal rows did (3.2.0: a row replaced in
place, or an identifier completed later, is not credited with an earlier push) - a range forecast only when its exact
manifest entry, its frozen bytes and its confirmation row each reached main strictly before its window start (3.3.0);
only the pushes up to the cutoff are needed, and all of them: a missing pushed commit in that history, or no complete
push history -> insufficient, never pass); and the evaluation clock (before the cutoff: pending). Targets (unchanged): >= 97% of slot
intervals hold a persisted **critical-success** collector record (`cadence.critical_success`, the one shared
definition) from a run not started by a person (95 intervals: at most 2 empty); no gap over 45 min (the acceptance
target - the 90-minute watchdog limit is a different rule); every range decision published eligibly (validated through the RC1D contract and
`range_contract.eligibility`, never a stored `eligible` flag); PS1 validated
(launch, protocol and lifecycle checked first; expected decisions from the launch and the schedule; only "executed" by
one verified-chain execution filled before the deadline, a recorded no-rebalance, or not expected under an operator
pause/termination count; unknown actions, invalid chains, duplicates, late fills, missing or contradictory launch
evidence fail); every collector run classified by execution stage (a never-started or failed-before-execution run is a
missed execution, not a persistence loss; an executed run with no stored record and no valid yield receipt is lost
output, whatever its title); empty scoring backlog; no person and no unknown lineage in the critical chain.
Initiation is resolved from Actions metadata, never from actor identity: workflow_run children through their named
parent (2.27 titles) or the unique parent able to raise the event; recovery chains through their root and named parent;
roots outside the window are fetched individually. **Strict unattended certification** counts only verified starts and
external dispatches matched one-to-one to an execution in a validated timer-provider export (`--timer-receipts`,
schema `timer-receipts/1`, bound by hash: provider and job id equal to the pinned `docs/acceptance/timer.json`, target
this repository's recovery.yml dispatch POST on main with trigger=external, export provenance, unique ids, HTTP 2xx -
any defect rejects the whole export; job 8579326 pinned Oct 7 2026; the console keeps only ~50 executions (~12.5 h), so an export must be read within about half a day of the window it covers - no capture job exists: the operator exports it, and a window whose export was not taken in time stays uncertified (Oct 7));
"timer-corroborated" (owner token, on the cadence, no receipt) supports continuity but not certification, so a window
whose targets pass on corroboration alone is reported `service_verdict: pass`, `verdict: insufficient`. The output binds
the checker version and code hashes, the evaluated commit, every consulted file's hash and the normalized Actions
evidence's hash (query bounds, pagination, runs, parents, jobs/steps). Exit codes: 0 pass, 1 fail, 2 invalid, 3 pending,
4 insufficient. A failed window stays failed; a retry is a new window. Results are kept under
`docs/acceptance/results/<window>/` with their evidence; a corrected checker's re-evaluation is a labelled supplementary
audit beside the result of record, never a replacement.

**Shallow fetch (repo 2.30.5).** The collector checks out main at depth 1, so every persistence fetch is bounded
(`--depth`, `PERSIST_FETCH_DEPTH`, default 10) and the rebase replays only this job's commits
(`git rebase --onto <fetched tip> <previous tip>`). An unbounded fetch after a merge commit walks the merged branch's
history below the shallow boundary - the whole repository (1.5 GB in a reproduction) - and timed out on three Oct 26
runs. A depth-10 fetch of the same merge took 7 s and 14 MB. Recovered: `docs/incidents/2026-10-26-collector-persistence.md`.

**Persistence stages (repo 2.30).** `scripts/commit_push.sh` separates three stages and logs each with its class,
ending with `persistence: CONFIRMED ...` or `persistence: NOT CONFIRMED class=... stage=...`: a bounded **fetch** of the
branch (45 s per attempt, `PERSIST_FETCH_CAP_S`), retried on timeouts, disconnects, resets and DNS failures within the
budget and stopped at once on authentication, permission, missing-repository or host-key failures; a local **rebase**
onto the fetched tip, aborted only when a rebase is actually in progress (a content conflict stops with the data kept
locally); and the **push** (60 s, `PERSIST_PUSH_CAP_S`), where a rejection because main moved leads back to fetch +
rebase, an authentication or ruleset refusal stops, and a transport failure leaves the outcome uncertain - the remote is
read back and the push counts only if its tip is HEAD or descends from it. The writer guard re-checks every outgoing
commit before each push; nothing is ever force-pushed. Run 39333253907 (Oct 19, 22:15Z) failed because 2.29's
`git pull --rebase` hung to its cap and the job exited with budget left; its retained rows are restored late by PR #47.

**Restoring a failed push (repo 2.26).** A collector run whose push fails uploads `collector-recovery-<run id>` (7-day
retention). `python scripts/restore_failed_run.py --zip <archive> --sha256 <GitHub digest> --run <id> --artifact <id>`
verifies the digest and keeps, byte-identical, only rows whose identity the repository lacks under
`data/restored/collector-<id>/`, with a receipt in `data/restored/receipts.jsonl`; reviewed by pull request. Restored
rows are not read by forecasts, scores, paper executions or the lab, and the failed run stays a persistence failure.
A research-lab run whose persist job never ran (2.27, `scripts/preserve_research_artifact.py`) is handled differently:
the verified archive is kept byte-identical under `data/restored/research-<run>/artifact.zip` and the publication gate
(`scripts/merge_research.py`) is run as a dry run on a copy of the checkout, with its result in the receipt, but the
outputs are not merged into the live research files - the lab's freeze time (`t_persisted`) is the computing run's data
cutoff, and publishing hours later would present the freeze as on time. The next lab run recomputes and freezes them.

**Independent alerting.** The external scheduler's failure notifications cover a refused dispatch call; GitHub's
failed-run notifications cover a failing dispatcher or service watch. Neither reports a silence of the external
scheduler itself. From 2.30.9 the watchdog's external-timer step does, but only when the watchdog starts (see
"Native schedule as the secondary trigger"). The operator declined an independent alert on Nov 11 2026.

**Release gate (repo 2.24.1; push guard 2.25).** `release-check.yml` (job `release`, check context `release`) verifies `SHA256SUMS`
and `desk/release.json` on every pull request. The gate makes it required on `main` with a ruleset. GitHub does not
accept the GitHub Actions app as a ruleset bypass actor (import refused it as "an invalid actor", Oct 3 2026), so the
data workflows push with a write **deploy key** instead of the workflow token: `scripts/commit_push.sh` uses the
repository secret `DESK_DEPLOY_KEY` when it is set (SSH to GitHub, host keys read from `api.github.com/meta` over
HTTPS; from 2.26 authenticated with the job's token, retried within the budget, validated and reused within
the job - `scripts/github_host_keys.py`) and the workflow token otherwise. Only the nine persistence steps receive the secret. The ruleset requires
`release` on `main` and lets deploy keys bypass it, so data writes land while every other push to `main` - including
the owner's - needs a commit whose `release` check passed. The ruleset has **no pull-request rule** (read Oct 4 2026):
a pull request is the working process, not an enforced requirement. To enforce it, import
`ruleset_main_with_pr.json` (delivered with 2.25: the same ruleset plus a `pull_request` rule with zero required
approvals; deploy keys still bypass). Since 2.25 `scripts/commit_push.sh` refuses to commit or push anything outside
the calling job's documented outputs (`DESK_WRITER`, `scripts/writers.json`, `scripts/push_guard.py`): the staged
changes before committing and every outgoing commit before each push, re-checked after a rebase; deletions,
symlinks, merge commits and files in the release manifest's scope are refused for every writer. Deploy-key pushes trigger push workflows (token pushes do
not); `fixtures.yml` and `release-check.yml` skip data-only paths. Residual risk: whoever holds the key can push
unchecked; rotate it by replacing the deploy key and the secret together.

Order of operations: (1) merge the pull request that adds the key path (no effect without the secret); (2) create an
ed25519 key pair, add the public half under Settings → Deploy keys with write access and the private half as the
Actions secret `DESK_DEPLOY_KEY`; (3) confirm a data run logs `persistence: deploy key`; (4) import
`ruleset-probe` (target `refs/heads/ruleset-probe`, bypass: deploy keys) and dispatch `release-check.yml` on that
branch - its probe version must land a deploy-key push and have a workflow-token push refused; (5) import the same
ruleset for `main` and confirm the next data commit lands and a direct push is refused. If the secret is ever
removed while the ruleset is active, data pushes fail visibly (the persistence step fails; nothing is lost silently
from the run's own logs). With the gate on, a phone edit to `main` (for example committing
`streams/<stream>/terminated.json` to stop a stream) goes through GitHub's "Propose changes" pull request and is
merged once its check passes.

## Forecasts from a phone

Open an issue titled `forecast ...`, with the JSON forecast as its body or in a single
JSON code block. Only the repository owner is accepted. Invalid issues stay open; edit
the body to retry. The bot closes a valid issue only after registration and `git push`
succeed. If acknowledgement fails after a successful push, reconciliation uses the saved
receipt to complete it without changing the original registration time.

Use `registry/_TEMPLATE.json` as a schema example. Set future dates and a new ID before use.
Without `start_utc`, intake uses the next five-minute boundary. Specify an explicit later
start if that leaves too little time for the job to run. All times require explicit UTC
and whole minutes. Forecast horizons are limited to 31 days and 100 events.

**Issues and repository contents are public.** Field validation rejects unexpected keys;
it cannot recognize private account information embedded in allowed prose. Do not include
positions, balances, account IDs, or private desk notes. Information is public as soon as
an issue is submitted, before the bot can validate it.

Directly committed registry files use the same schema and are frozen on the collector's
first sighting. Their registration must precede their start. Run registration locally
only for development; GitHub records label the registering commit.

## Desk range forecasts (desk/, 2.15; hardened 2.16, 2.17)

One run is one attempt for the last 4H close, logged in `state/range_attempts.jsonl` whatever happens.
`refit` validates the month's fit (`range_contract.validate_fit`: month, spec, models, term order,
coefficient shape and finiteness, residual quantiles, training cutoff, calendar prefix) and builds it
once when a month begins, from the retained history chain (`desk/research/o21/inputs` plus
`desk/inputs/refit/`) and the days since. `forecast` pulls the last 400 closed 4H bars and 96 hours of
DVOL, applies the admissibility policy (bars must be `ok`; DVOL `incomplete` only with the decision
candle present, `malformed`/conflicting never), writes the input bundle (`desk/inputs/YYYY-MM/`), and
registers three `range-rc1d-*` forecasts in one transaction (`registration.register_batch`). The
workflow pushes, then `confirm` verifies the entries on `origin/main` and records the time; a second
push persists that. A run more than an hour after the close logs `skipped` (a scheduled run then fails
visibly). A decision whose earlier attempt recorded a window is refused, not retried.

`status` writes `reports/range_status.json` (per-horizon reader state, expected decisions reconciled
with outcomes: missing, skipped, failed, abandoned, registered-pending, late/ineligible, scored;
production vs other runs; orphans; integrity failures; legacy records) and `reports/range.md`.
`replay <id>` rebuilds a registered forecast offline from its bundle, fit and calendar, each resolved by content
hash (current file, `desk/calendars/`, or Git history). 2.16: forecasts expire at decision + 4h + 75 min (capped at
the window end) whether read fresh or from the cached status file; `status` separates due decisions from the
current one still inside its run window; the reader and scoring apply the strict RC1D checks and never crash on
malformed state; `refit` fills only an unpublished trailing archive segment from validated live bars.

2.17: reads are **as of** a time - a forecast is readable only once its decision, preparation, registration and
publication confirmation have all happened, the newest such record governs, and a cached result applied to an
earlier time is `unavailable` (the 2.16 reader returned the newest record for any time, which failed the 12:00Z
preflight on Sep 26). Reader and scorer share `range_contract.eligibility`; the strict checks derive the exact
window with `range_contract.window` and chronology (prepared <= registered <= confirmed). Every run of
`range.yml` logs its stages and terminal outcome in `state/range_runs.jsonl` (`desk/range_ops.py`, stdlib
only), so a failure before forecasting is reported as `failed` with its stage and reason - never as a forecast,
a window, or a generic `in-progress`. `range-score.yml` scores matured range forecasts hourly
(`range_job.py score`, idempotent; attempts in `state/range_scoring.jsonl`; per-horizon states in the status);
`range-monitor.yml` (`desk/range_monitor.py`, read-only, stdlib only) fails on failed or absent runs in its
12-hour window, a stale last eligible publication, a stale status file, a current forecast that is not valid on
its own clock, or overdue scoring, and cross-checks the Actions run list. A failed run keeps the monitor red until
it leaves that window (Sep 29 2026: the 04:00Z preflight failure kept four monitor runs red, 05:58Z-18:00Z;
green from 21:57Z). The weekly report scores the issue-intake streams; it does not score range forecasts.

## Scoring contract

- Empty, gapped, duplicated, malformed, or non-finite price data cannot produce a score.
  Incomplete forecasts remain retryable. One unscorable forecast does not prevent other
  valid forecasts from being scored.
- Price bars cover `[start, horizon)` exactly. Terminal “above” and “below” are strict
  comparisons. A flat lean is reported as `flat`, not a win for either direction.
- Same-minute race ties retain both log-score and Brier bounds. Log probabilities use a
  documented `1e-4` clip; Brier scores use the original probability.
- Predicates read each series by what its stamp means (`schema.SERIES_KIND`, measured live
  2026-09-22). **Snapshot** series — the Binance account/position ratios, Binance OI and the OKX
  account ratio — describe the value *as of* the stamp: `at_utc 06:00Z` reads the row stamped
  06:00. **Interval** series — Binance taker volumes, OKX mark/index candles, DVOL — describe
  `[stamp, stamp + step)` and are read at their close: `at_utc 06:00Z` reads the row stamped
  05:00 for an hourly series. `by_utc` requires every expected observation after start through
  the deadline. (2.1 read every series at its close, so a snapshot predicate was scored one
  interval late — an hour for the `_1h` series; no forecast had been registered.)
- `range` events forecast lr = ln(max high ÷ min low) over `[start, horizon)` as quantiles
  q10/q50/q90 (runbook E2's target). Scores: realized lr; whether it fell inside q10–q90; pinball
  loss per quantile; `abs_error_lr` = |q50 − realized| in lr units; `abs_error_log_lr` =
  |ln q50 − ln realized|, E2's primary loss (its baselines are fitted on ln lr); and QLIKE on
  range², E2's secondary loss. The report prints each by name.
- `interval` events also carry the interval (Winkler) score: width plus 2/α times any miss.
- Only the fixed-cadence series and fields listed in `schema.SERIES` are machine-scored.
  Variable-cadence settled funding is collected but is not a supported predicate input.
- Each completed forecast retains its frozen input SHA-256, scorer version, full normalized
  price bars, predicate observations used, and an evidence hash. Evidence is stored before
  the append-only score record that refers to it.
- Manual predicates stay labeled `manual`; no truth value is inferred.

## Registration and provenance

`state/forecast_manifest.json` indexes exact-byte forecast snapshots in `registry/frozen/`.
Deleting or editing the visible registry file does not remove the frozen forecast from the
scoring queue. Reusing an ID with different bytes is rejected; create a new ID instead.
Scores key on ID plus full forecast hash. Legacy score files are preserved and flagged for
manual migration rather than silently rescored.

New data rows carry `code_version`, `code_commit`, and `observed_at` (the time the completed
fetch is written). Research views admit a row only after both `observed_at` and its knowledge
time: stamp + 5 minutes for snapshot series (the desk's M-01, verified on the Binance archive),
the interval close for interval series. Existing observations retain their original bytes and provenance.
We do not invent availability timestamps for legacy rows. Three legacy DVOL duplicate
rows remain in the supplied snapshot; reports count unique timestamps and disclose them.

These controls provide a reproducible workflow, not a tamper-proof external registry.
Anyone with repository write access can change the code and state. Protect the default
branch and review changes according to your operating policy.

## History recovery and storage

Backward history fetches are staged. A failed page, pagination stall, or page cap does not
advance that series' checkpoint. Retry resumes from the previous successful checkpoint.
Corrupt state fails visibly instead of resetting. Writes are atomic per file, and row
identities are deduplicated so a process interrupted between data and checkpoint writes
can retry safely. Files are not one cross-file database transaction; a consistent remote
Git commit is the persisted collection boundary.

Unexpected source gaps remain visible in reports. If a checkpoint has fallen outside
source retention, use an explicit backfill after reviewing the gap. A measured HTTP 400
boundary is tolerated only during Binance backfill after older data has been received;
other failures retain the prior checkpoint.

**Five-minute series in daily files from 2026-12-01 (repo 2.30.11).** Measured on a full clone on Nov 11 2026:
the repository's history was 2.45 GiB in 12,630 commits, and the five Binance 5-minute series
(`data/series/binance_*_5m/`) were 1,427 MB of it - about 5,400 stored versions of each monthly file at 15-80 KB a
version, although a version adds three rows. Rows stamped at or after 2026-12-01T00:00:00Z go to
`data/series/<name>/YYYY-MM-DD.jsonl`; earlier rows, including any later backfill of them, stay in the monthly
files. Row content, identities and checkpoints are unchanged, and every reader takes all `*.jsonl` in the directory
and keys rows by stamp. The switch is on a month boundary because inside a month a daily name sorts before the
monthly one. Hourly series stay monthly. Not established until it runs: how much smaller the stored versions are -
compare the per-version size of the December files on a full clone with the figures above.

Forward-only books use daily files so each routine commit rewrites a small file:
`data/options/deribit_btc/YYYY-MM-DD.jsonl` (every BTC option with non-zero OI: instrument, OI in
BTC, mark IV; underlying price per expiry; about 30 KB per run) and
`data/hl_positions/btc/YYYY-MM-DD.jsonl` (BTC positions of the top 200 Hyperliquid accounts by
account value, with liquidation price and cross/isolated leverage; the ranking is refreshed every
six hours from the ~40 MB leaderboard and cached in `state/checkpoints.json`). Every snapshot
carries `status`: `complete`, or `degraded` with the failing accounts (`failed`) or excluded
option rows (`excluded`) named. A response without the documented structure counts as failed —
`{}` is never an empty account. Half or more accounts failing, or over 5% of option rows
invalid, stores nothing and records the run as failed.

At the 15-minute cadence one routine run stores about 44 KB of text (options 31 KB, Hyperliquid
map 5 KB, snapshot 5 KB, run record 3 KB; about 12 KB gzipped), roughly 4 MB a day and 125 MB a
month before git compression, on top of history series and liquidations, which do not grow with
the cadence. Watch repository size; see the limitations in CHANGELOG 2.6.

**2.7 storage.** One routine run now stores about 97 KB of text: options 36 KB (schema 2),
Hyperliquid account sample 36 KB, v1 BTC position map 5 KB, snapshot 6 KB, 1-minute price batches
7 KB (five series, 15 bars each), run record 3.5 KB, enrichment 2 KB; plus the hourly option
quote record (68 KB). That is roughly 11 MB a day and 330 MB a month before git compression -
about 2.7 times the 2.6 rate. Reversible reductions: `OPTIONS_SCHEMA=1` (drops the panel, the
quote records and the listing log) and `HL_SAMPLING_POLICY=v1` (drops the account sample and
enrichment). The research lab adds well under 1 MB a day. Move closed months to dedicated storage
before the repository approaches 1 GB.

Monthly JSONL files retain first observations. Source revisions do not overwrite them.
This release does not implement general revision history for every exchange series.
Liquidation retention and later appearance of orders are tracked separately.

Storage growth depends on activity, snapshot size, forecasts, and retained scoring evidence.
The former “0.5 MB/day, fine for years” estimate is not a capacity guarantee. Monitor repository
size and move long-lived history/evidence to dedicated storage if needed.

## Research tests and skill revisions

Numerical/software regressions live in `regression/`. Prospective research designs live in
`tests/` and use the interface in `tests/_template.py`.

The report says **post-registration**, not “clean.” The framework checks decision time,
input cutoff, outcome maturity, and duplicate group/decision episodes. Use
`ctx.as_of(decision_ms)` for point-in-time inputs. New collection data is eligible only
after its `observed_at` time and interval close. Legacy observations without an availability
stamp are excluded from these views. Historical prices use an event-time cutoff and do
not establish historical API availability.

Test registration fingerprints include the test file and root Python modules. Changes to
those dependencies restart its registration clock. Custom imports, custom data access,
statistical independence, and the test's actual logic still require review. Arbitrary
repository Python is trusted code, not a sandbox. Counts and descriptive intervals do not
establish an edge or authorize a skill change.

## Research lab (lab-2.2, revisions 2.8-2.10)

**Parked designs (2.30.10; operator decision, Nov 11 2026).** `research_lab_ops.json` lists designs the scheduled
lab does not run: B1-underwater-adds, D1-active-twap and E1-liquidity-recovery. The lab's code is unchanged -
`scripts/lab_designs.py` prints the remaining ids and the workflow passes them as `lab.run --designs`. A parked
design keeps its design file, registration, ledger rows and last evidence card; nothing is retired, and it reaches
no checkpoint while parked. `reports/research.md` lists only the designs that ran; `reports/feasibility.md` marks
the parked ones (their measured limiting factor is kept) and gives them no checkpoint estimate. Why B1: in run 42976436886 (Nov 11) it took 2,126.8 of the
lab's 2,353.5 seconds with zero test episodes in 45 observable days, and the lab step had grown from 2 minutes on
Oct 7 to 48.75 minutes on Nov 10 against a 50-minute job limit - one slower run from cancelling every lab cycle.
Without the three, the same code over the same data ran in 215 seconds locally. To unpark, remove the entry by pull
request; first check how the design's hourly control selection treats the parked interval (not established).
The Hyperliquid cohort capture continues (operator decision): C1 still uses it.

```sh
python -m lab.run update                         # as-of replay over stored data
python -m lab.run update --reconstruct-days 60   # plus an exploratory historical reconstruction
python -m lab.run update --no-write              # compute and print only
python -m lab.run update --now MS                # reproduce a past cutoff (read-only)
python scripts/repro_integrity.py [CODE_ROOT]    # the 2.7 review's reproductions, before/after
python scripts/repro_integrity_29.py [CODE_ROOT] # the 2.8 review's reproductions, before/after
python scripts/replay_controls_210.py CODE DATA CUTOFF_MS   # hourly controls, before/after (read-only)
python scripts/repro_controls_211.py [CODE_ROOT]            # 2.10 review: cutoff and authority, before/after
python scripts/repro_publication_212.py [CODE_ROOT]         # 2.11 review: publication gate and canonical merge, before/after
```

**Evaluation versions.** A design (`lab/designs/*.json`) is evaluated under a version id that
binds the design file to the semantic implementation: detector module, labels and costs,
baseline, evaluation rules, evidence attribution and the collector constants the inputs depend on
(`lab/versioning.py`; docstring-free AST hashes, so comment and documentation edits and data
commits never start a new version, while any logic change does). The first run that sees a
version stamps its clock in `state/lab_registrations.json`, never rewritten.

**Decisions are as-of replays.** Every input is used only from its availability; a late required
input delays the decision and more than 60 minutes of delay excludes it; optional inputs
(funding, spot flow, spreads) are used only if already available. Decision time = latest required
input + 60 s ASSUMED processing - an assumption, not a measurement: the lab runs every 6 hours.
The first lab run that computes a decision freezes it (`t_persisted`); later data never changes a
frozen decision, and a decision that appears only after its time was already covered is a late
replay, excluded from evaluation. Episodes of frozen decisions are formed in the order the
decisions became known, so a decision learned later can join an episode but never displace its
head. Time fields are defined in `lab/asof.py`.

**Phases.** `reanalysis` (decisions before registration, re-read under the current logic),
`evaluation` (frozen decisions after registration) and `exploratory` (history fetched later).
Only evaluation can promote.

**Sample accounting.** Per group and horizon: raw firings, collapsed episodes, scorable labels,
retained observations (deterministic thinning on actual label intervals `[entry_t, exit_t)`, so
two decisions entering at the same bar count once) and dependence blocks (overlapping intervals
or the same UTC day, across groups). Intervals resample blocks. Nothing is called independent.

**Comparison observations (controls).** Bar-based modules (A, D, G, H) take one control per
whole-hour bar close. The collection-based modules (B accounts, C liquidation exposure, F options)
take one per UTC hour of required-input availability (`lab/controls.py`, policy
`hourly-first-available-1`): the candidate whose required inputs (C: account observation and the
same run's mark; F: the option record only, never funding; B: both account observations) became
available earliest, ties by source time then input key; decision time = that availability + 60 s
assumed processing, never re-dated to the hour; the existing late-input exclusion applies; an hour
without an eligible candidate has no control and a recorded reason. The first lab run freezes each
hour's control (`research/v2/<design>/<version>/controls/`, first record wins); later data,
reruns and merges never replace it, a stored selection is used only at cutoffs after it was made,
and a frozen control counts as known (for checkpoints and baseline training) only from then.
Since 2.11 a candidate or stored control is usable only when its inputs and its decision (inputs
+ 60 s) - and for a stored one its persistence - are within the cutoff; otherwise the hour is
`pending_processing` or the record is withheld (never rewritten or replaced). A writing run appends
its proposals under a lock, reads the stored records back and uses those (a proposal that lost is
`superseded`); a read-only run writes nothing and marks its own selections `provisional`.
Controls are validated before labelling, the labelled controls are compared with the stored ones
(fingerprints), and any unresolved conflict or mismatch is a RESEARCH INTEGRITY FAILURE in the
report that makes the lab exit 1; `scripts/merge_research.py` rejects an incoming batch computed
from a losing selection or checkpoint (exit 3, nothing merged).
Since 2.12 that integrity check is a precondition of evaluation (`experiments.input_integrity`,
run after labelling and before anything is written): a design using hourly controls whose check
fails or is incomplete is **blocked** - no frozen decision, outcome or checkpoint is written (a
recorded "supported" checkpoint is shown as history and cannot override it), its watermark is not
advanced so a later valid run evaluates the same decisions as new, no proposal is made, and its
card names the reasons and the last valid result. Bar-based designs report `not_required`. All
evaluation writes of a design happen only after every variant has run without error.
`evidence.publication` is the one publication decision (card, report, proposals, summary); the lab
writes it per design in `--summary lab-summary.json` (schema `lab_summary/2`: design, evaluation
version, cutoff, validation status and reasons, publication decision), and the persist job's merge
refuses (exit 4, nothing merged) a batch whose rows, cards, index, reports or watermarks are
missing, stale or contradict it. Merge equality is canonical JSON (key order and whitespace
ignored; values, array order and types significant), so reformatted copies of stored records
neither conflict nor duplicate.
Cards and `reports/research.md` show comparison coverage: hours covered, eligible and selected,
missing hours with reasons, delay after the hour, closed versus partial hours, and per horizon the
controls selected / mature / scorable / retained / baseline-usable. Only the design's primary
horizon decides status and proposals; secondary horizons are descriptive.

**Checkpoints.** A verdict is only ever produced at a scheduled look (1, 1.5, 2, 3 x the
minimum), from a precisely bounded dataset: cutoff C = the earliest time at which the look's n
retained test observations were known (outcome available per `label_available`, and decision
frozen). The reference or controls, the test group's direction mix, severity, dependence blocks,
baseline training rows and predictions, data quality and the family's variant count are all as of
C, so later observations cannot enter. The look's manifest (every input row and prediction, the
criteria, cutoff and version), its sha256, the checks and the verdict are appended once to
`research/v2/<design>/<version>/checkpoints.jsonl` and never recomputed; each run re-checks the
record against current data and reports drift (what differs) without changing it. A look whose n
observations are not yet known is pending. Correcting a completed checkpoint takes a new
evaluation version, which keeps the old records.

**Promotion ("supported")** needs, at a recorded checkpoint, all of: at most 10% incomplete labels
among the test labels that ended by the cutoff; >= 100 retained test observations in >= 20 blocks;
a multiplicity-adjusted interval (alpha 0.10 / (variants tried in the family by the cutoff x 4
looks)) excluding zero in the declared direction; an out-of-sample baseline for the primary horizon
(OLS on prior 60-minute return, volatility and aligned funding, fitted on same-horizon controls
whose labels were available before each UTC day and before the cutoff) identifiable for >= 80% and
its residual difference excluding zero the same way; comparable event severity for event-group
references; and the same sign in both halves. A missing baseline or quality blocks promotion; a
wrong-side interval retires the version. Every horizon has its own baseline in the summaries, and
a horizon without enough same-horizon controls shows no baseline comparison. "Supported" is not a
claim of profitability, and a skill-change proposal is written only from a supported checkpoint
whose manifest re-verifies, quoting that checkpoint.

**Outputs** (all under the version namespace): `research/v2/<design>/<version>/events|outcomes/`,
`research/v2/<design>/<version>/checkpoints.jsonl`, `research/v2/<design>/<version>/controls/` (B, C, F),
`research/v2/experiments/`, `research/v2/ledger/`, `research/evidence/v2/<design>@<version>.json`,
`research/evidence/index.json` (current, superseded and legacy cards), `reports/research.md`,
`reports/skill_proposals.md`. The lab-1.0 outputs from 2.7 (`research/evidence/cards`,
`research/experiments`, `research/ledger`, `state/lab_registered.json`) are kept as recorded,
marked legacy in the index, and never written again.

**Reports.** The Research lab workflow also refreshes `reports/latest.md` every 6 hours
(`report.py --coverage-only`: coverage and dataset freshness, no forecast scoring). Every report
states its generation time, input cutoff, code versions and per-dataset freshness; the weekly
report still does the scoring. Outputs computed on an older checkout are merged
(`scripts/merge_research.py`) so a newer report or row is never overwritten.

**Module inputs and current limits.** A flow absorption and G cross-asset need 7 and 14 days of
stored 1-minute bars (collected from 2.7 on; reconstruction runs meanwhile). B account behaviour,
C liquidation exposure and D TWAP lifecycle use the Hyperliquid v2 sample; C is sampled exposure,
never market inventory. Transfers and liquidations are attributed transaction by transaction to
the transition interval (t0, t1], matched to account, coin and side, with explicit
partial/failed/unchecked coverage states (`lab/hlevidence.py`). E liquidity recovery needs the streaming service and reports
"unavailable" without it. F options/perp disagreement needs about two weeks of option records for
its z-scores (each history value is used only from its own availability: skew from the option
record, funding from its snapshot; a value not yet available is missing, never filled); its test group counts only quote-qualified events (the 25-delta legs of the ~7-day
expiry passed freshness, two-sided, spread, expiry and mark-inside-quotes checks), and a separately
labelled mark-only variant is descriptive and never promotable. H deleveraging uses OKX liquidations (bankruptcy prices) and the OKX insurance fund;
Bybit, Deribit and Binance deleveraging data are not available to the collector.

**Skill evaluation.** `python -m lab.skill_eval --current DIR --revision DIR` compares two skill
directories: file hashes and diff, the case checks in `lab/skill_eval_cases.json`, and an
evidence audit that flags any sentence calling a design supported, validated or an edge when its
card says otherwise. Add `--live --model MODEL` with `ANTHROPIC_API_KEY` set to also compare
replies to the cases' prompts; without a key it says so and does nothing else. Output goes to
`~/.jbm-skill-eval` (or `--out`), never inside the repository, and neither skill directory is
modified.

**Streaming service.** See [stream/README.md](../stream/README.md): what it records, how to run and
deploy it, measured resource use, and the infrastructure decision it is waiting for.

`skillcheck.py` was retired in 2.30.10: it checked a four-file skill package layout that no longer exists, and
the package carries its own `check_package.py`. Review weekly report candidates against the package before
adopting any conclusion. No trading-performance claims are made by this release.

## Nov 29 2026 review tools (2.31.0)

- After the Dec 1 cutover: `python scripts/check_series_cutover.py` (exit 1 on missing-daily or failed; gaps are
  reported, not failures).
- PS1 lifecycle: `python ps1_lifecycle.py` (read-only check) / `--apply` (runs in Research streams before the report).
- Calendar shadow: `python scripts/calendar_shadow.py --ahead-days 45` (read-only).
- DIR1 shadow: `python scripts/dir1_shadow.py --end <ISO> --hours 24` (fixture mode, temporary folder).
- Descriptive diagnostics: `python scripts/diagnostics_nov29.py`.

## Month-boundary rehearsal (2.32.1)

`python scripts/rehearse_month_boundary.py` runs every production start-up test against next month's files, offline and
in a temporary copy. It runs on each pull request. Run it by hand after changing a workflow's test command or the
range job's monthly files. A production gate holds only tests of the code that job runs.

## RC1E range stream (2.32.0)

RC1E (`research_tools/range_rc1e.py`) runs inside the range workflows after RC1D and never gates it. Read
`reports/range_rc1e_status.json`: `registration.ok`, attempts by state (`frozen`, `published`, `abstained`, `failed`),
scores by status, and the calendar's `forecastable_until_utc`. `abstained` with a calendar reason means the current
calendar does not cover the decision: re-verify the schedules, update `calendars/current_calendar.json` (and the
package's copy) with a new `retrieved_utc`, and RC1E resumes at the next decision. A changed RC1E module refuses to
forecast until `streams/range-rc1e/registration.json` accepts its bytes (append to `modules` with the reason).
Commands: `python -m research_tools.range_rc1e refit|forecast|confirm|score|status|replay <id>`.

## Spot order-book recorder (2.35.0)

`spot-book.yml` records the displayed spot books of five exchanges once per quarter hour on the branch `spot-book-data`; nothing in
production reads it. **Stop it:** repository variable `SPOT_BOOK` = `off` (Settings > Secrets and variables > Actions > Variables).
Remove the variable to start it again; the quarter hours in between are not recoverable. A red run means no exchange answered, the run
started more than four minutes late, or the branch did not confirm the file; one failed exchange is a green run whose file says so.
It adds about 96 runs a day, so a repository-wide run listing nears GitHub's 1,000-result limit sooner: a 24 h service acceptance
window (33 h of runs) still fits.
