# Operational health

Generated 2026-12-02T18:00:36Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-01T23:38:54Z (1101.7 min); 6 silence(s) over 90 min in the last 72 h, longest 1124 min. Native starts per closed day: 2026-11-29 3 of 97 automated runs; 2026-11-30 2 of 96 automated runs; 2026-12-01 2 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-02T17:58:37Z (2.0 min); last automated activity 2026-12-02T17:58:37Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 1, recovery 94; 94 of 95 slot intervals hold an automated critical success (94 hold any automated activity); longest gap between successes 30.4 min.

**Range decisions:** 12-01T12:00 published; 12-01T16:00 published; 12-01T20:00 published; 12-02T00:00 published; 12-02T04:00 published; 12-02T08:00 published; 12-02T12:00 published; 12-02T16:00 published.

**PS1 decisions:** 12-01T12:00 executed; 12-01T16:00 executed; 12-01T20:00 executed; 12-02T00:00 executed; 12-02T04:00 executed; 12-02T08:00 executed; 12-02T12:00 executed; 12-02T16:00 executed.

**PS1 report coverage:** 0.8411 as of 2026-12-02T16:33:12.790Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-02T20:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-02T11:20:29Z: success; last success 2026-12-02T11:20:17Z); range-monitor.yml heartbeat stale (last run 2026-12-02T07:19:02Z: success; last success 2026-12-02T07:18:51Z); range-readiness.yml heartbeat stale (last run 2026-12-01T11:10:29Z: success; last success 2026-12-01T11:09:54Z); newest scheduled start of any workflow 2026-12-02T13:38:00Z.

**External timer (primary trigger):** silent; 90 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-02T00:12:00Z, 2026-12-02T16:42:00Z, 2026-12-02T16:57:00Z, 2026-12-02T17:12:00Z, 2026-12-02T17:27:00Z, 2026-12-02T17:42:00Z; last arrival 2026-12-02T16:27:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-02T17:57:11Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-02T17:58:54Z.