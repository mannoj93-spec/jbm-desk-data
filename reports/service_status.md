# Service status

Generated 2026-12-22T04:00:51Z by service-status-1.0.0. 1 stopped; 1 unknown; 1 degraded; 6 recovering; 9 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| B1 companion benchmark | stopped | 2026-12-21T04:00:00Z | 2026-12-20T04:00:00Z | 0/6 | 0 of 6 decisions registered in time in 24 h | desk: open the Range forecasts and Research streams runs in GitHub Actions and compare their start times |
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| turnover study | recovering |  | 2026-12-22T00:21:24Z | 1/6 | running again; 1 of 6 in the last 24 h, older misses remain until 2026-12-22T20:00:00Z |  |
| range calibration study | recovering |  | 2026-12-22T00:21:07Z | 1/6 | running again; 1 of 6 in the last 24 h, older misses remain until 2026-12-22T20:00:00Z |  |
| state v2 study | recovering |  | 2026-12-22T03:03:35Z | 4/24 | running again; 4 of 24 in the last 24 h, older misses remain until 2026-12-22T23:00:00Z |  |
| paired flow study | recovering |  | 2026-12-22T03:03:34Z | 14/94 | running again; 14 of 94 in the last 24 h, older misses remain until 2026-12-22T23:30:00Z |  |
| exchange stress capture | recovering |  | 2026-12-22T03:03:46Z | 7/47 | running again; 7 of 47 in the last 24 h, older misses remain |  |
| liquidation revision capture | recovering |  | 2026-12-22T03:03:49Z | 16/96 | running again; 16 of 96 in the last 24 h, older misses remain |  |
| data collector | ok |  | 2026-12-22T03:58:49Z | 94/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-22T03:57:01Z |  | last arrival 4 min ago; 96 of 96 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-22T00:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-22T00:00:00Z |  | newest forecast is for 2026-12-22T00:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| options capture | ok |  | 2026-12-22T02:14:59Z | 23/23 | 23 of 23 in the last 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-22T00:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | stopped |  |  | 0/24 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 187/350 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 187/350 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 177/350 | at least 420 | 2027-04-24T04:19:34Z | 497 | reachable |
| state v1 (legacy) | 421/1402 | at least 1680 | 2027-04-22T21:12:41Z | 1663 | reachable |
| paired flow | 3489/5607 | at least 6720 | 2027-04-22T18:31:17Z | 8451 | reachable |
| state v2 | 836/1348 | at least 1680 | 2027-04-25T00:00:00Z | 2128 | reachable |
| PS1 paper sizing, C2 | 419/481 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 376 | reachable |
| B1 companion, 4h interval | 197/449 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
