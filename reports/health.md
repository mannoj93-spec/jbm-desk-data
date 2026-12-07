# Operational health

Generated 2026-12-07T15:37:11Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-07T15:35:07Z (2.1 min); 10 silence(s) over 90 min in the last 72 h, longest 672 min. Native starts per closed day: 2026-12-04 2 of 96 automated runs; 2026-12-05 3 of 98 automated runs; 2026-12-06 4 of 98 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-07T15:35:07Z (2.1 min); last automated activity 2026-12-07T15:35:07Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 93; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 20.3 min.

**Range decisions:** 12-06T08:00 published; 12-06T12:00 published; 12-06T16:00 published; 12-06T20:00 published; 12-07T00:00 published; 12-07T04:00 published; 12-07T08:00 published; 12-07T12:00 published.

**PS1 decisions:** 12-06T08:00 executed; 12-06T12:00 executed; 12-06T16:00 executed; 12-06T20:00 executed; 12-07T00:00 executed; 12-07T04:00 executed; 12-07T08:00 executed; 12-07T12:00 executed.

**PS1 report coverage:** 0.8528 as of 2026-12-07T12:25:57.677Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-07T16:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-07T13:30:14Z: success; last success 2026-12-07T13:30:02Z); range-monitor.yml heartbeat stale (last run 2026-12-07T02:54:39Z: success; last success 2026-12-07T02:54:30Z); range-readiness.yml heartbeat fresh (last run 2026-12-07T03:46:21Z: success; last success 2026-12-07T03:46:09Z); newest scheduled start of any workflow 2026-12-07T15:33:12Z.

**External timer (primary trigger):** arriving; 97 of 97 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-07T15:27:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-07T15:27:12Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-07T15:28:57Z.