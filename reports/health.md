# Operational health

Generated 2026-12-20T08:15:34Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-20T04:50:03Z (205.5 min); 16 silence(s) over 90 min in the last 72 h, longest 494 min. Native starts per closed day: 2026-12-17 5 of 99 automated runs; 2026-12-18 4 of 96 automated runs; 2026-12-19 5 of 100 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-20T08:13:47Z (1.8 min); last automated activity 2026-12-20T08:13:47Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 6, recovery 95; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 18.1 min.

**Range decisions:** 12-19T00:00 published; 12-19T04:00 published; 12-19T08:00 published; 12-19T12:00 published; 12-19T16:00 published; 12-19T20:00 published; 12-20T00:00 published; 12-20T04:00 published.

**PS1 decisions:** 12-19T04:00 executed; 12-19T08:00 executed; 12-19T12:00 executed; 12-19T16:00 executed; 12-19T20:00 no-rebalance; 12-20T00:00 executed; 12-20T04:00 executed; 12-20T08:00 pending.

**PS1 report coverage:** 0.8702 as of 2026-12-20T05:50:50.507Z; due since and not covered: none.

**Range availability:** status expired (expires 2026-12-20T08:15:00Z); 24h expired on this clock; 4h expired on this clock; 72h expired on this clock.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-20T02:24:31Z: success; last success 2026-12-20T02:24:15Z); range-monitor.yml heartbeat fresh (last run 2026-12-20T07:09:04Z: success; last success 2026-12-20T07:08:50Z); range-readiness.yml heartbeat fresh (last run 2026-12-20T01:24:34Z: success; last success 2026-12-20T01:24:11Z); newest scheduled start of any workflow 2026-12-20T07:08:50Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-20T08:12:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-20T08:12:13Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-20T08:14:16Z.