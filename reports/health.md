# Operational health

Generated 2026-12-29T18:30:55Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-29T16:53:23Z (97.5 min); 13 silence(s) over 90 min in the last 72 h, longest 630 min. Native starts per closed day: 2026-12-26 5 of 94 automated runs; 2026-12-27 4 of 96 automated runs; 2026-12-28 3 of 93 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-29T18:29:06Z (1.8 min); last automated activity 2026-12-29T18:29:06Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 3, recovery 88; 90 of 95 slot intervals hold an automated critical success (90 hold any automated activity); longest gap between successes 29.8 min.

**Range decisions:** 12-28T12:00 published; 12-28T16:00 published; 12-28T20:00 published; 12-29T00:00 published; 12-29T04:00 published; 12-29T08:00 published; 12-29T12:00 published; 12-29T16:00 published.

**PS1 decisions:** 12-28T12:00 executed; 12-28T16:00 executed; 12-28T20:00 executed; 12-29T00:00 executed; 12-29T04:00 executed; 12-29T08:00 executed; 12-29T12:00 executed; 12-29T16:00 executed.

**PS1 report coverage:** 0.8729 as of 2026-12-29T17:19:44.411Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-29T20:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** fresh (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2026-12-29T18:03:39Z: success; last success 2026-12-29T18:03:05Z); range-monitor.yml heartbeat fresh (last run 2026-12-29T14:00:56Z: success; last success 2026-12-29T14:00:42Z); range-readiness.yml heartbeat fresh (last run 2026-12-29T04:24:02Z: success; last success 2026-12-29T04:23:38Z); newest scheduled start of any workflow 2026-12-29T18:03:05Z.

**External timer (primary trigger):** silent; 30 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-28T18:27:00Z, 2026-12-28T18:42:00Z, 2026-12-28T18:57:00Z, 2026-12-28T19:12:00Z, 2026-12-28T19:27:00Z, 2026-12-28T19:42:00Z, 2026-12-28T19:57:00Z, 2026-12-28T20:12:00Z, 2026-12-28T20:27:00Z, 2026-12-28T20:42:00Z, 2026-12-28T21:12:00Z, 2026-12-28T21:42:00Z, 2026-12-28T22:12:00Z, 2026-12-28T23:12:00Z, 2026-12-28T23:27:00Z, 2026-12-28T23:42:00Z, 2026-12-28T23:57:00Z, 2026-12-29T00:12:00Z, 2026-12-29T00:57:00Z, 2026-12-29T01:12:00Z, 2026-12-29T01:27:00Z, 2026-12-29T01:42:00Z, 2026-12-29T01:57:00Z, 2026-12-29T02:27:00Z, 2026-12-29T02:57:00Z, 2026-12-29T03:12:00Z, 2026-12-29T03:27:00Z, 2026-12-29T03:57:00Z, 2026-12-29T04:12:00Z, 2026-12-29T04:57:00Z, 2026-12-29T05:12:00Z, 2026-12-29T05:27:00Z, 2026-12-29T05:42:00Z, 2026-12-29T05:57:00Z, 2026-12-29T06:12:00Z, 2026-12-29T06:27:00Z, 2026-12-29T06:42:00Z, 2026-12-29T06:57:00Z, 2026-12-29T07:12:00Z, 2026-12-29T07:27:00Z, 2026-12-29T07:42:00Z, 2026-12-29T07:57:00Z, 2026-12-29T08:12:00Z, 2026-12-29T08:27:00Z, 2026-12-29T08:42:00Z, 2026-12-29T08:57:00Z, 2026-12-29T09:12:00Z, 2026-12-29T09:27:00Z, 2026-12-29T09:42:00Z, 2026-12-29T09:57:00Z, 2026-12-29T10:12:00Z, 2026-12-29T10:27:00Z, 2026-12-29T10:42:00Z, 2026-12-29T10:57:00Z, 2026-12-29T11:12:00Z, 2026-12-29T11:27:00Z, 2026-12-29T11:42:00Z, 2026-12-29T11:57:00Z, 2026-12-29T12:12:00Z, 2026-12-29T12:27:00Z, 2026-12-29T12:42:00Z, 2026-12-29T17:12:00Z, 2026-12-29T17:27:00Z, 2026-12-29T17:42:00Z, 2026-12-29T17:57:00Z, 2026-12-29T18:12:00Z; last arrival 2026-12-29T16:57:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-29T18:27:16Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-29T18:30:26Z.