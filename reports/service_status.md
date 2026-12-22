# Service status

Generated 2026-12-22T11:31:23Z by service-status-1.0.0. 1 unknown; 1 degraded; 7 recovering; 9 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| turnover study | recovering |  | 2026-12-22T08:22:36Z | 3/6 | running again; 3 of 6 in the last 24 h, older misses remain until 2026-12-22T20:00:00Z |  |
| range calibration study | recovering |  | 2026-12-22T08:22:20Z | 3/6 | running again; 3 of 6 in the last 24 h, older misses remain until 2026-12-22T20:00:00Z |  |
| state v2 study | recovering |  | 2026-12-22T10:03:19Z | 11/23 | running again; 11 of 23 in the last 24 h, older misses remain until 2026-12-22T23:00:00Z |  |
| paired flow study | recovering |  | 2026-12-22T10:33:47Z | 44/94 | running again; 44 of 94 in the last 24 h, older misses remain until 2026-12-22T23:30:00Z |  |
| exchange stress capture | recovering |  | 2026-12-22T10:34:00Z | 22/47 | running again; 22 of 47 in the last 24 h, older misses remain |  |
| liquidation revision capture | recovering |  | 2026-12-22T10:03:37Z | 44/92 | running again; 44 of 92 in the last 24 h, older misses remain |  |
| B1 companion benchmark | recovering |  | 2026-12-22T08:00:00Z | 2/6 | 2 of 6 decisions registered in time in 24 h |  |
| data collector | ok |  | 2026-12-22T11:29:35Z | 94/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-22T11:27:01Z |  | last arrival 4 min ago; 96 of 96 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-22T08:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-22T08:00:00Z |  | newest forecast is for 2026-12-22T08:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| options capture | ok |  | 2026-12-22T10:14:53Z | 23/23 | 23 of 23 in the last 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-22T08:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | stopped |  |  | 0/23 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 189/352 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 189/352 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 177/352 | at least 420 | 2027-04-24T04:19:34Z | 497 | reachable |
| state v1 (legacy) | 421/1410 | at least 1680 | 2027-04-22T21:12:41Z | 1655 | reachable |
| paired flow | 3520/5637 | at least 6720 | 2027-04-22T18:31:17Z | 8451 | reachable |
| state v2 | 843/1356 | at least 1680 | 2027-04-25T00:00:00Z | 2127 | reachable |
| PS1 paper sizing, C2 | 421/483 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 376 | reachable |
| B1 companion, 4h interval | 198/451 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
