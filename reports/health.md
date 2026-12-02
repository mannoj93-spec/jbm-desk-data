# Operational health

Generated 2026-12-02T00:30:52Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-01T23:38:54Z (52.0 min); 7 silence(s) over 90 min in the last 72 h, longest 1124 min. Native starts per closed day: 2026-11-29 3 of 97 automated runs; 2026-11-30 2 of 96 automated runs; 2026-12-01 2 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-02T00:29:09Z (1.7 min); last automated activity 2026-12-02T00:29:09Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 2, recovery 93; 94 of 95 slot intervals hold an automated critical success (94 hold any automated activity); longest gap between successes 30.4 min.

**Range decisions:** 11-30T16:00 published; 11-30T20:00 published; 12-01T00:00 published; 12-01T04:00 published; 12-01T08:00 published; 12-01T12:00 published; 12-01T16:00 published; 12-01T20:00 published.

**PS1 decisions:** 11-30T20:00 executed; 12-01T00:00 executed; 12-01T04:00 executed; 12-01T08:00 executed; 12-01T12:00 executed; 12-01T16:00 executed; 12-01T20:00 executed; 12-02T00:00 pending.

**PS1 report coverage:** 0.8389 as of 2026-12-01T23:20:01.583Z; due since and not covered: none.

**Range availability:** status expired (expires 2026-12-02T00:25:00Z); 24h expired on this clock; 4h expired on this clock; 72h expired on this clock.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-01T12:17:35Z: success; last success 2026-12-01T12:17:22Z); range-monitor.yml heartbeat stale (last run 2026-12-01T07:55:44Z: success; last success 2026-12-01T07:55:32Z); range-readiness.yml heartbeat fresh (last run 2026-12-01T11:10:29Z: success; last success 2026-12-01T11:09:54Z); newest scheduled start of any workflow 2026-12-02T00:21:38Z.

**External timer (primary trigger):** gaps; 95 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-02T00:12:00Z; last arrival 2026-12-02T00:27:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-02T00:27:10Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-02T00:29:05Z.