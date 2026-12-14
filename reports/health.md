# Operational health

Generated 2026-12-14T05:00:12Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-13T23:06:39Z (353.5 min); 6 silence(s) over 90 min in the last 72 h, longest 1025 min. Native starts per closed day: 2026-12-11 1 of 96 automated runs; 2026-12-12 2 of 96 automated runs; 2026-12-13 2 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-14T04:58:34Z (1.6 min); last automated activity 2026-12-14T04:58:34Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 2, recovery 95; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 20.4 min.

**Range decisions:** 12-12T20:00 published; 12-13T00:00 published; 12-13T04:00 published; 12-13T08:00 published; 12-13T12:00 published; 12-13T16:00 published; 12-13T20:00 published; 12-14T00:00 published.

**PS1 decisions:** 12-13T00:00 executed; 12-13T04:00 executed; 12-13T08:00 executed; 12-13T12:00 executed; 12-13T16:00 executed; 12-13T20:00 executed; 12-14T00:00 executed; 12-14T04:00 no-rebalance.

**PS1 report coverage:** 0.8618 as of 2026-12-14T04:24:28.934Z; due since and not covered: 12-14T04:00 no-rebalance.

**Range availability:** status within expiry (expires 2026-12-14T08:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-13T23:49:16Z: success; last success 2026-12-13T23:49:06Z); range-monitor.yml heartbeat fresh (last run 2026-12-14T01:23:53Z: success; last success 2026-12-14T01:23:44Z); range-readiness.yml heartbeat fresh (last run 2026-12-13T09:45:59Z: success; last success 2026-12-13T09:45:42Z); newest scheduled start of any workflow 2026-12-14T03:59:57Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-14T04:57:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-14T04:57:10Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-14T04:59:04Z.