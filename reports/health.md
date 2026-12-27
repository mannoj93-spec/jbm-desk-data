# Operational health

Generated 2026-12-27T14:45:46Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-27T09:24:12Z (321.6 min); 14 silence(s) over 90 min in the last 72 h, longest 461 min. Native starts per closed day: 2026-12-24 5 of 96 automated runs; 2026-12-25 4 of 96 automated runs; 2026-12-26 5 of 94 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-27T14:44:12Z (1.6 min); last automated activity 2026-12-27T14:44:12Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 89; 92 of 95 slot intervals hold an automated critical success (92 hold any automated activity); longest gap between successes 42.6 min.

**Range decisions:** 12-26T08:00 published; 12-26T12:00 published; 12-26T16:00 published; 12-26T20:00 published; 12-27T00:00 published; 12-27T04:00 published; 12-27T08:00 published; 12-27T12:00 published.

**PS1 decisions:** 12-26T08:00 executed; 12-26T12:00 executed; 12-26T16:00 executed; 12-26T20:00 executed; 12-27T00:00 no-rebalance; 12-27T04:00 executed; 12-27T08:00 executed; 12-27T12:00 executed.

**PS1 report coverage:** 0.8696 as of 2026-12-27T12:32:25.868Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-27T16:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-27T09:28:11Z: success; last success 2026-12-27T09:27:53Z); range-monitor.yml heartbeat fresh (last run 2026-12-27T07:50:26Z: failure, found a problem: actions: range.yml run 52000583917 (2026-12-26T19:57:52Z) concluded cancelled with no record in the repository; last success 2026-12-26T15:55:55Z); range-readiness.yml heartbeat fresh (last run 2026-12-27T01:52:44Z: success; last success 2026-12-27T01:52:20Z); newest scheduled start of any workflow 2026-12-27T13:58:18Z.

**External timer (primary trigger):** silent; 0 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-26T14:42:00Z, 2026-12-26T14:57:00Z, 2026-12-26T15:12:00Z, 2026-12-26T15:27:00Z, 2026-12-26T15:42:00Z, 2026-12-26T15:57:00Z, 2026-12-26T16:12:00Z, 2026-12-26T16:27:00Z, 2026-12-26T16:42:00Z, 2026-12-26T16:57:00Z, 2026-12-26T17:12:00Z, 2026-12-26T17:27:00Z, 2026-12-26T17:42:00Z, 2026-12-26T17:57:00Z, 2026-12-26T18:12:00Z, 2026-12-26T18:27:00Z, 2026-12-26T18:42:00Z, 2026-12-26T18:57:00Z, 2026-12-26T19:12:00Z, 2026-12-26T19:27:00Z, 2026-12-26T19:42:00Z, 2026-12-26T19:57:00Z, 2026-12-26T20:12:00Z, 2026-12-26T20:27:00Z, 2026-12-26T20:42:00Z, 2026-12-26T20:57:00Z, 2026-12-26T21:12:00Z, 2026-12-26T21:27:00Z, 2026-12-26T21:42:00Z, 2026-12-26T21:57:00Z, 2026-12-26T22:12:00Z, 2026-12-26T22:27:00Z, 2026-12-26T22:42:00Z, 2026-12-26T22:57:00Z, 2026-12-26T23:12:00Z, 2026-12-26T23:27:00Z, 2026-12-26T23:42:00Z, 2026-12-26T23:57:00Z, 2026-12-27T00:12:00Z, 2026-12-27T00:27:00Z, 2026-12-27T00:42:00Z, 2026-12-27T00:57:00Z, 2026-12-27T01:12:00Z, 2026-12-27T01:27:00Z, 2026-12-27T01:42:00Z, 2026-12-27T01:57:00Z, 2026-12-27T02:12:00Z, 2026-12-27T02:27:00Z, 2026-12-27T02:42:00Z, 2026-12-27T02:57:00Z, 2026-12-27T03:12:00Z, 2026-12-27T03:27:00Z, 2026-12-27T03:42:00Z, 2026-12-27T03:57:00Z, 2026-12-27T04:12:00Z, 2026-12-27T04:27:00Z, 2026-12-27T04:42:00Z, 2026-12-27T04:57:00Z, 2026-12-27T05:12:00Z, 2026-12-27T05:27:00Z, 2026-12-27T05:42:00Z, 2026-12-27T05:57:00Z, 2026-12-27T06:12:00Z, 2026-12-27T06:27:00Z, 2026-12-27T06:42:00Z, 2026-12-27T06:57:00Z, 2026-12-27T07:12:00Z, 2026-12-27T07:27:00Z, 2026-12-27T07:42:00Z, 2026-12-27T07:57:00Z, 2026-12-27T08:12:00Z, 2026-12-27T08:27:00Z, 2026-12-27T08:42:00Z, 2026-12-27T08:57:00Z, 2026-12-27T09:12:00Z, 2026-12-27T09:27:00Z, 2026-12-27T09:42:00Z, 2026-12-27T09:57:00Z, 2026-12-27T10:12:00Z, 2026-12-27T10:27:00Z, 2026-12-27T10:42:00Z, 2026-12-27T10:57:00Z, 2026-12-27T11:12:00Z, 2026-12-27T11:27:00Z, 2026-12-27T11:42:00Z, 2026-12-27T11:57:00Z, 2026-12-27T12:12:00Z, 2026-12-27T12:27:00Z, 2026-12-27T12:42:00Z, 2026-12-27T12:57:00Z, 2026-12-27T13:12:00Z, 2026-12-27T13:27:00Z, 2026-12-27T13:42:00Z, 2026-12-27T13:57:00Z, 2026-12-27T14:12:00Z, 2026-12-27T14:27:00Z; last arrival 2026-12-25T18:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-27T14:42:15Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-27T14:44:31Z.