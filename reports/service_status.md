# Service status

Generated 2026-12-29T16:16:20Z by service-status-1.0.0. 1 unknown; 3 degraded; 14 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| range forecasts (RC1D) | degraded | 2026-12-29T16:15:00Z | 2026-12-29T12:00:00Z |  | no current forecast at 4h | desk: open the Range forecasts runs in GitHub Actions |
| range calibration study | degraded | 2026-12-29T12:00:00Z | 2026-12-29T08:23:12Z | 2/5 | the last 1 missed | desk: watch the next opportunity |
| data collector | ok |  | 2026-12-29T16:14:14Z | 90/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-29T16:12:02Z |  | last arrival 4 min ago; 96 of 96 on time in 24 h |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-29T12:00:00Z |  | newest forecast is for 2026-12-29T12:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| turnover study | ok |  | 2026-12-29T12:15:27Z | 5/5 | 5 of 5 in the last 24 h |  |
| state v2 study | ok |  | 2026-12-29T15:03:45Z | 22/23 | 22 of 23 in the last 24 h |  |
| paired flow study | ok |  | 2026-12-29T15:33:49Z | 93/94 | 93 of 94 in the last 24 h |  |
| exchange stress capture | ok |  | 2026-12-29T15:34:07Z | 47/47 | 47 of 47 in the last 24 h |  |
| liquidation revision capture | ok |  | 2026-12-29T15:03:59Z | 92/92 | 92 of 92 in the last 24 h |  |
| options capture | ok |  | 2026-12-29T15:15:19Z | 23/23 | 23 of 23 in the last 24 h |  |
| B1 companion benchmark | ok |  | 2026-12-29T12:00:00Z | 6/6 | 6 of 6 decisions registered in time in 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-29T12:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | ok |  |  | 14/23 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 232/396 | at least 421 | 2027-04-22T21:12:42Z | 496 | reachable |
| turnover, 365-day review | 232/396 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 274 | reachable |
| range calibration | 211/396 | at least 420 | 2027-04-24T04:19:34Z | 487 | reachable |
| state v1 (legacy) | 510/1583 | at least 1680 | 2027-04-22T21:12:41Z | 1573 | reachable |
| paired flow | 4211/6329 | at least 6720 | 2027-04-22T18:31:17Z | 8450 | reachable |
| state v2 | 1014/1529 | at least 1680 | 2027-04-25T00:00:00Z | 2125 | reachable |
| PS1 paper sizing, C2 | 459/526 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 371 | reachable |
| B1 companion, 4h interval | 241/494 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
