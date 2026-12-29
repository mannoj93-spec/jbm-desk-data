# Operational health

Generated 2026-12-29T02:30:56Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-29T01:09:03Z (81.9 min); 12 silence(s) over 90 min in the last 72 h, longest 630 min. Native starts per closed day: 2026-12-26 5 of 94 automated runs; 2026-12-27 4 of 96 automated runs; 2026-12-28 3 of 93 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-29T02:29:01Z (1.9 min); last automated activity 2026-12-29T02:29:01Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 3, recovery 89; 91 of 95 slot intervals hold an automated critical success (91 hold any automated activity); longest gap between successes 33.8 min.

**Range decisions:** 12-27T20:00 published; 12-28T00:00 published; 12-28T04:00 published; 12-28T08:00 published; 12-28T12:00 published; 12-28T16:00 published; 12-28T20:00 published; 12-29T00:00 published.

**PS1 decisions:** 12-27T20:00 executed; 12-28T00:00 executed; 12-28T04:00 executed; 12-28T08:00 executed; 12-28T12:00 executed; 12-28T16:00 executed; 12-28T20:00 executed; 12-29T00:00 executed.

**PS1 report coverage:** 0.8719 as of 2026-12-29T00:34:44.072Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-29T04:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** fresh (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2026-12-29T02:24:55Z: success; last success 2026-12-29T02:24:36Z); range-monitor.yml heartbeat fresh (last run 2026-12-28T20:23:37Z: success; last success 2026-12-28T20:23:14Z); range-readiness.yml heartbeat fresh (last run 2026-12-28T02:21:24Z: success; last success 2026-12-28T02:20:41Z); newest scheduled start of any workflow 2026-12-29T02:24:36Z.

**External timer (primary trigger):** gaps; 95 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-29T02:12:00Z; last arrival 2026-12-29T02:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-29T02:27:17Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-29T02:29:27Z.