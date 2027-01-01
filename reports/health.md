# Operational health

Generated 2027-01-01T15:44:50Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2027-01-01T15:43:02Z (1.8 min); 12 silence(s) over 90 min in the last 72 h, longest 513 min. Native starts per closed day: 2026-12-29 4 of 92 automated runs; 2026-12-30 4 of 95 automated runs; 2026-12-31 3 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2027-01-01T15:43:02Z (1.8 min); last automated activity 2027-01-01T15:43:02Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 92; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 22.7 min.

**Range decisions:** 12-31T08:00 published; 12-31T12:00 published; 12-31T16:00 published; 12-31T20:00 published; 01-01T00:00 published; 01-01T04:00 published; 01-01T08:00 published; 01-01T12:00 published.

**PS1 decisions:** 12-31T08:00 executed; 12-31T12:00 executed; 12-31T16:00 executed; 12-31T20:00 executed; 01-01T00:00 executed; 01-01T04:00 executed; 01-01T08:00 executed; 01-01T12:00 executed.

**PS1 report coverage:** 0.875 as of 2027-01-01T12:55:28.055Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2027-01-01T16:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2027-01-01T09:48:06Z: success; last success 2027-01-01T09:47:54Z); range-monitor.yml heartbeat fresh (last run 2027-01-01T08:56:30Z: success; last success 2027-01-01T08:56:18Z); range-readiness.yml heartbeat fresh (last run 2027-01-01T03:11:00Z: success; last success 2027-01-01T03:10:35Z); newest scheduled start of any workflow 2027-01-01T15:41:14Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2027-01-01T15:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2027-01-01T15:42:26Z.
Recovery study-watch: fresh; passed; last check completion 2027-01-01T15:44:40Z.