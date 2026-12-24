# Operational health

Generated 2026-12-24T06:30:49Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-24T05:56:07Z (34.7 min); 12 silence(s) over 90 min in the last 72 h, longest 579 min. Native starts per closed day: 2026-12-21 3 of 94 automated runs; 2026-12-22 4 of 97 automated runs; 2026-12-23 4 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-24T06:28:57Z (1.9 min); last automated activity 2026-12-24T06:28:57Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 92; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 24.2 min.

**Range decisions:** 12-23T00:00 published; 12-23T04:00 published; 12-23T08:00 published; 12-23T12:00 published; 12-23T16:00 published; 12-23T20:00 published; 12-24T00:00 published; 12-24T04:00 published.

**PS1 decisions:** 12-23T00:00 executed; 12-23T04:00 executed; 12-23T08:00 executed; 12-23T12:00 executed; 12-23T16:00 no-rebalance; 12-23T20:00 executed; 12-24T00:00 executed; 12-24T04:00 executed.

**PS1 report coverage:** 0.8704 as of 2026-12-24T06:05:04.245Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-24T08:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-24T01:56:59Z: success; last success 2026-12-24T01:56:39Z); range-monitor.yml heartbeat fresh (last run 2026-12-23T22:17:47Z: success; last success 2026-12-23T22:17:18Z); range-readiness.yml heartbeat fresh (last run 2026-12-24T02:54:35Z: success; last success 2026-12-24T02:54:11Z); newest scheduled start of any workflow 2026-12-24T05:52:54Z.

**External timer (primary trigger):** silent; 7 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-23T06:42:00Z, 2026-12-23T06:57:00Z, 2026-12-23T08:12:00Z, 2026-12-23T08:27:00Z, 2026-12-23T08:42:00Z, 2026-12-23T08:57:00Z, 2026-12-23T09:12:00Z, 2026-12-23T09:27:00Z, 2026-12-23T09:42:00Z, 2026-12-23T09:57:00Z, 2026-12-23T10:12:00Z, 2026-12-23T10:27:00Z, 2026-12-23T10:42:00Z, 2026-12-23T10:57:00Z, 2026-12-23T11:12:00Z, 2026-12-23T11:27:00Z, 2026-12-23T11:42:00Z, 2026-12-23T12:12:00Z, 2026-12-23T12:27:00Z, 2026-12-23T12:57:00Z, 2026-12-23T13:12:00Z, 2026-12-23T13:27:00Z, 2026-12-23T13:42:00Z, 2026-12-23T13:57:00Z, 2026-12-23T14:12:00Z, 2026-12-23T14:27:00Z, 2026-12-23T14:42:00Z, 2026-12-23T14:57:00Z, 2026-12-23T15:12:00Z, 2026-12-23T15:27:00Z, 2026-12-23T15:42:00Z, 2026-12-23T15:57:00Z, 2026-12-23T16:12:00Z, 2026-12-23T16:27:00Z, 2026-12-23T16:42:00Z, 2026-12-23T16:57:00Z, 2026-12-23T17:12:00Z, 2026-12-23T17:27:00Z, 2026-12-23T17:42:00Z, 2026-12-23T17:57:00Z, 2026-12-23T18:12:00Z, 2026-12-23T18:27:00Z, 2026-12-23T18:42:00Z, 2026-12-23T18:57:00Z, 2026-12-23T19:12:00Z, 2026-12-23T19:27:00Z, 2026-12-23T19:42:00Z, 2026-12-23T19:57:00Z, 2026-12-23T20:12:00Z, 2026-12-23T20:27:00Z, 2026-12-23T20:42:00Z, 2026-12-23T20:57:00Z, 2026-12-23T21:12:00Z, 2026-12-23T21:27:00Z, 2026-12-23T21:42:00Z, 2026-12-23T21:57:00Z, 2026-12-23T22:12:00Z, 2026-12-23T22:27:00Z, 2026-12-23T22:42:00Z, 2026-12-23T22:57:00Z, 2026-12-23T23:12:00Z, 2026-12-23T23:27:00Z, 2026-12-23T23:42:00Z, 2026-12-23T23:57:00Z, 2026-12-24T00:12:00Z, 2026-12-24T00:27:00Z, 2026-12-24T00:42:00Z, 2026-12-24T00:57:00Z, 2026-12-24T01:12:00Z, 2026-12-24T01:27:00Z, 2026-12-24T01:42:00Z, 2026-12-24T01:57:00Z, 2026-12-24T02:12:00Z, 2026-12-24T02:27:00Z, 2026-12-24T02:42:00Z, 2026-12-24T02:57:00Z, 2026-12-24T03:12:00Z, 2026-12-24T03:27:00Z, 2026-12-24T03:42:00Z, 2026-12-24T03:57:00Z, 2026-12-24T04:12:00Z, 2026-12-24T04:27:00Z, 2026-12-24T04:42:00Z, 2026-12-24T04:57:00Z, 2026-12-24T05:12:00Z, 2026-12-24T05:27:00Z, 2026-12-24T05:42:00Z, 2026-12-24T05:57:00Z, 2026-12-24T06:12:00Z; last arrival 2026-12-23T12:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-24T06:27:15Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-24T06:29:17Z.