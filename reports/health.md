# Operational health

Generated 2026-12-18T23:42:16Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-18T23:40:25Z (1.8 min); 12 silence(s) over 90 min in the last 72 h, longest 1178 min. Native starts per closed day: 2026-12-15 1 of 97 automated runs; 2026-12-16 3 of 97 automated runs; 2026-12-17 5 of 99 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-18T23:40:25Z (1.8 min); last automated activity 2026-12-18T23:40:25Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 93; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 21.0 min.

**Range decisions:** 12-17T16:00 published; 12-17T20:00 published; 12-18T00:00 published; 12-18T04:00 published; 12-18T08:00 published; 12-18T12:00 published; 12-18T16:00 published; 12-18T20:00 published.

**PS1 decisions:** 12-17T16:00 executed; 12-17T20:00 executed; 12-18T00:00 executed; 12-18T04:00 executed; 12-18T08:00 executed; 12-18T12:00 executed; 12-18T16:00 executed; 12-18T20:00 executed.

**PS1 report coverage:** 0.8701 as of 2026-12-18T20:53:20.450Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-19T00:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-18T22:00:15Z: success; last success 2026-12-18T21:59:56Z); range-monitor.yml heartbeat fresh (last run 2026-12-18T21:19:18Z: success; last success 2026-12-18T21:19:03Z); range-readiness.yml heartbeat fresh (last run 2026-12-18T01:43:30Z: success; last success 2026-12-18T01:43:13Z); newest scheduled start of any workflow 2026-12-18T23:28:10Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-18T23:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-18T23:27:12Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-18T23:29:22Z.