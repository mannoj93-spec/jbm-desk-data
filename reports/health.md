# Operational health

Generated 2026-12-05T01:54:50Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-05T01:51:49Z (3.0 min); 5 silence(s) over 90 min in the last 72 h, longest 1518 min. Native starts per closed day: 2026-12-02 1 of 96 automated runs; 2026-12-03 1 of 96 automated runs; 2026-12-04 2 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-05T01:51:49Z (3.0 min); last automated activity 2026-12-05T01:51:49Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 3, recovery 94; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 19.9 min.

**Range decisions:** 12-03T20:00 published; 12-04T00:00 published; 12-04T04:00 published; 12-04T08:00 published; 12-04T12:00 published; 12-04T16:00 published; 12-04T20:00 published; 12-05T00:00 published.

**PS1 decisions:** 12-03T20:00 executed; 12-04T00:00 executed; 12-04T04:00 executed; 12-04T08:00 executed; 12-04T12:00 executed; 12-04T16:00 executed; 12-04T20:00 executed; 12-05T00:00 executed.

**PS1 report coverage:** 0.847 as of 2026-12-05T00:26:17.889Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-05T04:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-05T00:12:57Z: success; last success 2026-12-05T00:12:44Z); range-monitor.yml heartbeat fresh (last run 2026-12-04T18:26:38Z: success; last success 2026-12-04T18:26:30Z); range-readiness.yml heartbeat fresh (last run 2026-12-04T11:14:40Z: success; last success 2026-12-04T11:14:17Z); newest scheduled start of any workflow 2026-12-05T01:50:35Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-05T01:42:03Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-05T01:42:10Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-05T01:44:03Z.