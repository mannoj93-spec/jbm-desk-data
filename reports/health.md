# Operational health

Generated 2027-01-01T11:16:01Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2027-01-01T07:09:49Z (246.2 min); 12 silence(s) over 90 min in the last 72 h, longest 498 min. Native starts per closed day: 2026-12-29 4 of 92 automated runs; 2026-12-30 4 of 95 automated runs; 2026-12-31 3 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2027-01-01T11:14:13Z (1.8 min); last automated activity 2027-01-01T11:14:13Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 92; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 22.7 min.

**Range decisions:** 12-31T04:00 published; 12-31T08:00 published; 12-31T12:00 published; 12-31T16:00 published; 12-31T20:00 published; 01-01T00:00 published; 01-01T04:00 published; 01-01T08:00 published.

**PS1 decisions:** 12-31T04:00 executed; 12-31T08:00 executed; 12-31T12:00 executed; 12-31T16:00 executed; 12-31T20:00 executed; 01-01T00:00 executed; 01-01T04:00 executed; 01-01T08:00 executed.

**PS1 report coverage:** 0.8748 as of 2027-01-01T08:34:16.165Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2027-01-01T12:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** fresh (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2027-01-01T09:48:06Z: success; last success 2027-01-01T09:47:54Z); range-monitor.yml heartbeat fresh (last run 2027-01-01T08:56:30Z: success; last success 2027-01-01T08:56:18Z); range-readiness.yml heartbeat fresh (last run 2027-01-01T03:11:00Z: success; last success 2027-01-01T03:10:35Z); newest scheduled start of any workflow 2027-01-01T10:14:47Z.

**External timer (primary trigger):** silent; 0 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-31T11:12:00Z, 2026-12-31T11:27:00Z, 2026-12-31T11:42:00Z, 2026-12-31T11:57:00Z, 2026-12-31T12:12:00Z, 2026-12-31T12:27:00Z, 2026-12-31T12:42:00Z, 2026-12-31T12:57:00Z, 2026-12-31T13:12:00Z, 2026-12-31T13:27:00Z, 2026-12-31T13:42:00Z, 2026-12-31T13:57:00Z, 2026-12-31T14:12:00Z, 2026-12-31T14:27:00Z, 2026-12-31T14:42:00Z, 2026-12-31T14:57:00Z, 2026-12-31T15:12:00Z, 2026-12-31T15:27:00Z, 2026-12-31T15:42:00Z, 2026-12-31T15:57:00Z, 2026-12-31T16:12:00Z, 2026-12-31T16:27:00Z, 2026-12-31T16:42:00Z, 2026-12-31T16:57:00Z, 2026-12-31T17:12:00Z, 2026-12-31T17:27:00Z, 2026-12-31T17:42:00Z, 2026-12-31T17:57:00Z, 2026-12-31T18:12:00Z, 2026-12-31T18:27:00Z, 2026-12-31T18:42:00Z, 2026-12-31T18:57:00Z, 2026-12-31T19:12:00Z, 2026-12-31T19:27:00Z, 2026-12-31T19:42:00Z, 2026-12-31T19:57:00Z, 2026-12-31T20:12:00Z, 2026-12-31T20:27:00Z, 2026-12-31T20:42:00Z, 2026-12-31T20:57:00Z, 2026-12-31T21:12:00Z, 2026-12-31T21:27:00Z, 2026-12-31T21:42:00Z, 2026-12-31T21:57:00Z, 2026-12-31T22:12:00Z, 2026-12-31T22:27:00Z, 2026-12-31T22:42:00Z, 2026-12-31T22:57:00Z, 2026-12-31T23:12:00Z, 2026-12-31T23:27:00Z, 2026-12-31T23:42:00Z, 2026-12-31T23:57:00Z, 2027-01-01T00:12:00Z, 2027-01-01T00:27:00Z, 2027-01-01T00:42:00Z, 2027-01-01T00:57:00Z, 2027-01-01T01:12:00Z, 2027-01-01T01:27:00Z, 2027-01-01T01:42:00Z, 2027-01-01T01:57:00Z, 2027-01-01T02:12:00Z, 2027-01-01T02:27:00Z, 2027-01-01T02:42:00Z, 2027-01-01T02:57:00Z, 2027-01-01T03:12:00Z, 2027-01-01T03:27:00Z, 2027-01-01T03:42:00Z, 2027-01-01T03:57:00Z, 2027-01-01T04:12:00Z, 2027-01-01T04:27:00Z, 2027-01-01T04:42:00Z, 2027-01-01T04:57:00Z, 2027-01-01T05:12:00Z, 2027-01-01T05:27:00Z, 2027-01-01T05:42:00Z, 2027-01-01T05:57:00Z, 2027-01-01T06:12:00Z, 2027-01-01T06:27:00Z, 2027-01-01T06:42:00Z, 2027-01-01T06:57:00Z, 2027-01-01T07:12:00Z, 2027-01-01T07:27:00Z, 2027-01-01T07:42:00Z, 2027-01-01T07:57:00Z, 2027-01-01T08:12:00Z, 2027-01-01T08:27:00Z, 2027-01-01T08:42:00Z, 2027-01-01T08:57:00Z, 2027-01-01T09:12:00Z, 2027-01-01T09:27:00Z, 2027-01-01T09:42:00Z, 2027-01-01T09:57:00Z, 2027-01-01T10:12:00Z, 2027-01-01T10:27:00Z, 2027-01-01T10:42:00Z, 2027-01-01T10:57:00Z; last arrival 2026-12-30T16:57:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2027-01-01T11:12:11Z.
Recovery study-watch: fresh; passed; last check completion 2027-01-01T11:14:27Z.