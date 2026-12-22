"""One summary of what has stopped, and its incident (repo 2.33.0). Synthetic reports; no network."""
import datetime as dt
import io
import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import feasibility as F                                  # noqa: E402
import service_status as S                               # noqa: E402
from research_tools import coverage_budget as B          # noqa: E402

UTC = dt.timezone.utc
NOW = dt.datetime(2026, 12, 22, 2, 0, tzinfo=UTC)
ms = lambda t: int(t.timestamp() * 1000)                                                     # noqa: E731
ago = lambda m, now=NOW: S.iso(now - dt.timedelta(minutes=m))                               # noqa: E731


def program(due, good, miss, now=NOW, step=60, pend=0):
    """`due` closed opportunities, the last `miss` of them missed, the rest of the shortfall before the successes."""
    slots = [ms(now - dt.timedelta(minutes=step * (due - k))) for k in range(due)]
    st = ["missed"] * (due - good - miss) + ["ok"] * good + ["missed"] * miss
    return {"due": due, "successful": good, "coverage": good / due, "active_consecutive_misses": 0 if pend else miss, "pending_successful": pend,
            "last_success_ms": max((t for t, s in zip(slots, st) if s == "ok"), default=None),
            "opportunities": [{"slot": t, "state": s} for t, s in zip(slots, st)]}


def world(now=NOW, **change):
    dec = lambda k: S.due_decision(now) - dt.timedelta(hours=4 * k)                        # noqa: E731
    w = {
        "reports/health.json": {
            "generated_utc": ago(10, now), "integrity": {"malformed_lines": {}},
            "source": {"service": {"last_success_utc": ago(12, now)}, "coverage_24h": {"intervals": 95, "intervals_with_successful_automated_run": 94}},
            "monitors": {"state": "fresh", "dispatcher_state": "fresh", "could_not_execute": [], "recovery_checks": {"study-watch": {"last_executed": True}},
                         "external_timer": {"last_arrival_utc": ago(8, now), "on_time": 96, "opportunities": 96}},
            "decisions": {"ps1": {S.iso(dec(k)): "executed" for k in range(12)}}},
        "reports/market_study_health.json": {
            "generated_ms": ms(now - dt.timedelta(minutes=9)), "integrity": "ok", "paused": False,
            "studies": {"turnover": program(6, 6, 0, now, 240), "range": program(6, 6, 0, now, 240), "state": program(24, 24, 0, now),
                        "state_v2": program(24, 24, 0, now), "paired": program(95, 95, 0, now, 15)},
            "pilots": {"stress": program(47, 47, 0, now, 30), "liquidations": program(95, 95, 0, now, 15), "options": program(24, 24, 0, now)}},
        "reports/range_status.json": {
            "generated_utc": ago(40, now), "integrity_failures": [], "scoring": {h: {"overdue": 0, "scoring-failed": 0} for h in S.HORIZONS},
            "current": {h: {"state": "valid-current", "valid_until_utc": ago(-120, now), "decision_utc": S.iso(dec(0))} for h in S.HORIZONS}},
        "reports/range_rc1e_status.json": {
            "generated_utc": ago(40, now), "registration": {"ok": True}, "latest_forecast": f"range-rc1e-72h-{dec(0):%Y%m%dT%H%MZ}",
            "calendar": {"forecastable_until_utc": "2027-01-25T11:01:00Z"}},
        "reports/companion_b1.json": {"generated_utc": ago(60, now), "integrity": {"ok": True}},
        "reports/paper_ps1.json": {"generated_utc": ago(60, now), "integrity": {"ok": True}},
        "calendars/current_calendar.json": {"retrieved_utc": "2026-12-21T11:01:00Z"},
        "docs/acceptance/timer.json": {"token": {"expires_utc": "2027-06-01T00:00:00Z"}},
    }
    lines = {"streams/rc1d-b1/registry.jsonl": [{"decision_utc": S.iso(dec(k)), "horizon": "4h"} for k in range(8)],
             "state/range_publications.jsonl": [{"attempt": f"{S.iso(dec(k))}#1", "eligible": True} for k in range(8)]}
    files = {k: json.dumps(v) for k, v in w.items()}
    files.update({k: "\n".join(json.dumps(r) for r in v) for k, v in lines.items()})
    for k, v in change.items():
        files[k] = v
    return files


def edit(files, path, fn):
    d = json.loads(files[path]); fn(d)
    return dict(files, **{path: json.dumps(d)})


def look(files, now=NOW, **kw):
    d = S.evaluate(files.get, now, **kw)
    return d, {c["id"]: c for c in d["checks"]}


H, M, R = "reports/health.json", "reports/market_study_health.json", "reports/range_status.json"


class Summary(unittest.TestCase):
    def test_everything_running(self):
        d, _ = look(world())
        self.assertEqual((d["headline"], S.lines(d)), ("ok", []), S.lines(d))

    def test_a_healthy_collector_does_not_hide_a_stopped_study(self):
        """The December outage: collector and range fine, every study failing."""
        def stop(d):
            for k, step in (("turnover", 240), ("range", 240), ("state_v2", 60), ("paired", 15)):
                n = d["studies"][k]["due"]; d["studies"][k] = program(n, 0, n, step=step)
        d, c = look(edit(world(), M, stop))
        self.assertEqual((d["headline"], c["collector"]["state"], c["range-rc1d"]["state"]), ("stopped", "ok", "ok"))
        for k in ("study-turnover", "study-state-v2", "study-paired"):
            self.assertEqual(c[k]["state"], "stopped"); self.assertTrue(c[k]["since_utc"] and c[k]["action"] and c[k]["affected"])
        self.assertIn("turnover study: STOPPED since", "\n".join(S.lines(d)))

    def test_old_misses_in_the_window_are_not_a_new_failure(self):
        d, c = look(edit(world(), M, lambda d: d["studies"].update(state_v2=program(24, 3, 0), turnover=program(6, 0, 6, step=240, pend=1))))
        self.assertEqual((c["study-state-v2"]["state"], c["study-turnover"]["state"]), ("recovering", "recovering"))
        self.assertIn("older misses remain until", c["study-state-v2"]["detail"])
        self.assertEqual(c["study-state-v2"]["rolling_24h"]["coverage"], 0.125)                 # still counted

    def test_a_stale_monitor_certifies_nothing(self):
        d, c = look(world(), NOW + dt.timedelta(hours=3))
        self.assertEqual(c["monitors"]["state"], "unknown")
        self.assertEqual((c["collector"]["state"], c["external-timer"]["state"]), ("stopped", "unknown"))
        self.assertTrue(all(c[k]["state"] == "unknown" for k in ("study-turnover", "study-paired", "ps1", "record-integrity")))
        self.assertNotEqual(d["headline"], "ok")

    def test_missing_malformed_undated_and_future_reports(self):
        for text, state in ((None, "missing"), ("{", "malformed"), ("[]", "malformed"), ('{"studies": {}}', "undated"),
                            (json.dumps({"generated_utc": ago(-30)}), "future")):
            d, c = look(world(**{M: text}))
            self.assertEqual(d["reports"]["studies"]["state"], state)
            self.assertEqual(c["study-turnover"]["state"], "unknown", state)
        d, c = look(edit(world(), H, lambda d: d["source"]["service"].update(last_success_utc=ago(-30))))
        self.assertEqual(c["collector"]["state"], "unknown")
        self.assertEqual(look({})[0]["counts"]["ok"], 0)

    def test_missing_fields_are_unknown_not_healthy(self):
        d, c = look(edit(world(), M, lambda d: (d["studies"].pop("paired"), d["studies"]["turnover"].pop("active_consecutive_misses"))))
        self.assertEqual((c["study-paired"]["state"], c["study-turnover"]["state"]), ("unknown", "unknown"))
        d, c = look(edit(world(), R, lambda d: (d["current"].pop("72h"), d["scoring"].pop("24h"))))
        self.assertEqual((c["range-rc1d"]["state"], c["range-scoring"]["state"]), ("degraded", "unknown"))
        self.assertIn("72h", c["range-rc1d"]["detail"])

    def test_no_check_reads_the_wording_of_an_alert(self):
        base = look(world())[0]
        for words in (["No successful runs", "heartbeat older than 90 min"], ["alles kaputt"], []):
            self.assertEqual(look(edit(world(), M, lambda d, w=words: d.update(alerts=w)))[0]["checks"], base["checks"])

    def test_the_legacy_study_is_apart(self):
        d, c = look(edit(world(), M, lambda d: d["studies"].update(state=program(24, 0, 24))))
        self.assertEqual((d["headline"], c["study-state-v1"]["state"], c["study-state-v1"]["kind"]), ("ok", "stopped", "legacy"))
        self.assertEqual(c["study-state-v2"]["state"], "ok")

    def test_b1_is_judged_against_what_rc1d_confirmed(self):
        reg = "streams/rc1d-b1/registry.jsonl"
        w = world(); w[reg] = ""
        self.assertEqual(look(w)[1]["b1-companion"]["state"], "stopped")
        w = world(); w[reg] = "\n".join(w[reg].splitlines()[1:])
        self.assertEqual(look(w)[1]["b1-companion"]["state"], "degraded")
        w = world(); w["state/range_publications.jsonl"] = ""
        self.assertEqual(look(w)[1]["b1-companion"]["state"], "unknown")

    def test_integrity(self):
        d, c = look(edit(edit(world(), M, lambda d: d.update(integrity="failed")), H, lambda d: d["integrity"].update(malformed_lines={"data/x.jsonl": 2})))
        self.assertEqual((c["study-turnover"]["state"], c["record-integrity"]["state"]), ("stopped", "stopped"))
        self.assertEqual(look(edit(world(), R, lambda d: d.update(integrity_failures=["x"])))[1]["range-rc1d"]["state"], "stopped")


class Deadlines(unittest.TestCase):
    def token(self, now, **tok):
        return look(world(now, **{"docs/acceptance/timer.json": json.dumps({"token": tok})}), now)[1]["timer-token"]

    def test_the_thirty_day_warning(self):
        exp = "2027-01-04T00:00:00Z"
        for day, want in ((dt.datetime(2026, 12, 4, 23, tzinfo=UTC), "ok"), (dt.datetime(2026, 12, 5, 1, tzinfo=UTC), "degraded"),
                          (dt.datetime(2027, 1, 3, 23, tzinfo=UTC), "degraded"), (dt.datetime(2027, 1, 4, 1, tzinfo=UTC), "stopped")):
            self.assertEqual(self.token(day, expires_utc=exp)["state"], want, day)

    def test_an_unrecorded_expiry_stays_unknown_and_names_the_operator(self):
        c = self.token(NOW, expires_utc=None, earliest_possible_expiry_utc="2027-01-03T00:00:00Z")
        self.assertEqual((c["state"], c["owner"]), ("unknown", "operator")); self.assertIn("2027-01-03", c["detail"]); self.assertIn("never paste the token", c["action"])
        self.assertEqual(self.token(NOW, expires_utc="soon")["state"], "unknown")

    def test_calendar_readiness(self):
        for days, want in ((20, "ok"), (26, "degraded"), (36, "stopped")):
            t = dt.datetime(2026, 12, 21, 11, 1, tzinfo=UTC) + dt.timedelta(days=days)
            self.assertEqual(look(world(t), t)[1]["release-calendar"]["state"], want)

    def test_rc1e_stopped_when_it_misses_two_decisions(self):
        p = "reports/range_rc1e_status.json"
        for h, want in ((4, "degraded"), (8, "stopped")):
            t = S.due_decision(NOW) - dt.timedelta(hours=h)
            self.assertEqual(look(edit(world(), p, lambda d: d.update(latest_forecast=f"range-rc1e-72h-{t:%Y%m%dT%H%MZ}")))[1]["range-rc1e"]["state"], want)


class FakeGitHub:
    """Issues over HTTP, in memory."""
    def __init__(self):
        self.issues, self.calls = [], []

    def __call__(self, req, timeout=0):
        m, path = req.get_method(), req.full_url.split("/repos/o/r")[1]
        body = json.loads(req.data) if req.data else {}
        self.calls.append((m, path.split("?")[0]))
        if m == "GET" and path.startswith("/issues?"):
            out = [i for i in self.issues if i["state"] == "open"]
        elif m == "GET":
            out = self.issues[int(path.split("/")[2]) - 1]["thread"]
        elif path == "/issues":
            out = {"number": len(self.issues) + 1, "state": "open", "thread": [], "comments": 0, "title": body["title"], "body": body["body"],
                   "labels": [{"name": x} for x in body["labels"]], "updated_at": "2026-12-22T00:00:00Z"}
            self.issues.append(out)
        else:
            it = self.issues[int(path.split("/")[2]) - 1]
            if path.endswith("/comments"):
                it["thread"].append({"body": body["body"], "author_association": "NONE"}); it["comments"] += 1
            else:
                it.update(body)
            out = it
        return io.BytesIO(json.dumps(out).encode())


class Incidents(unittest.TestCase):
    def stopped(self, now, since):
        def f(d):
            n = int((now - since).total_seconds() // 14400)
            d["studies"]["turnover"] = program(6, max(0, 6 - n), min(6, n), now, 240)
        return S.evaluate(edit(world(now), M, f).get, now)

    def run_at(self, gh, doc, now, live=True):
        st = S.Issues("o/r", "tok", live, gh)
        return [o["op"] for o in S.notify(doc, st, now)], st

    def test_one_incident_from_first_failure_to_verified_recovery(self):
        gh, t0, seen = FakeGitHub(), NOW, []
        for q in range(0, 30 * 4):                                                    # every 15 minutes for 30 hours
            now = t0 + dt.timedelta(minutes=15 * q)
            seen += [(q / 4, o) for o in self.run_at(gh, self.stopped(now, t0 - dt.timedelta(hours=8)), now)[0]]
        self.assertEqual([o for _, o in seen].count("open"), 1)
        self.assertEqual(len(gh.issues), 1)
        esc = [h for h, o in seen if o == "escalate"]
        self.assertEqual(len(esc), 2, seen)                                            # 12 h and 24 h after the first failure; the 2 h step was already past
        good = t0 + dt.timedelta(hours=30)
        ops = [self.run_at(gh, S.evaluate(world(good + dt.timedelta(minutes=m)).get, good + dt.timedelta(minutes=m)), good + dt.timedelta(minutes=m))[0]
               for m in (0, 5, 15)]
        self.assertEqual(ops, [[], [], ["recover"]])                                    # two good looks at least ten minutes apart
        self.assertEqual(gh.issues[0]["state"], "closed")
        self.assertIn("Opportunities missed in between stay missed", gh.issues[0]["thread"][-1]["body"])

    def test_a_flicker_does_not_close_it(self):
        gh, bad = FakeGitHub(), lambda t: self.stopped(t, NOW - dt.timedelta(hours=8))      # noqa: E731
        t = lambda m: NOW + dt.timedelta(minutes=m)                                    # noqa: E731
        self.run_at(gh, bad(t(0)), t(0)); self.run_at(gh, S.evaluate(world(t(15)).get, t(15)), t(15)); self.run_at(gh, bad(t(30)), t(30))
        self.assertEqual(self.run_at(gh, S.evaluate(world(t(45)).get, t(45)), t(45))[0], [])
        self.assertEqual(gh.issues[0]["state"], "open"); self.assertEqual(len(gh.issues), 1)

    def test_acknowledged_stops_escalating_and_still_recovers(self):
        for how in ("label", "comment"):
            gh = FakeGitHub(); self.run_at(gh, self.stopped(NOW, NOW - dt.timedelta(hours=8)), NOW)
            if how == "label":
                gh.issues[0]["labels"].append({"name": "acknowledged"})
            else:
                gh.issues[0]["thread"].append({"body": "Ack, looking", "author_association": "OWNER", "created_at": "2026-12-22T02:10:00Z"}); gh.issues[0]["comments"] = 1
            ops = [self.run_at(gh, self.stopped(NOW + dt.timedelta(hours=h), NOW - dt.timedelta(hours=8)), NOW + dt.timedelta(hours=h))[0] for h in (5, 20, 45)]
            self.assertEqual(ops, [[], [], []], how)
            a = NOW + dt.timedelta(hours=46)
            self.run_at(gh, S.evaluate(world(a).get, a), a)
            b = a + dt.timedelta(minutes=15)
            self.assertEqual(self.run_at(gh, S.evaluate(world(b).get, b), b)[0], ["recover"])

    def test_a_strangers_ack_is_not_an_acknowledgement(self):
        gh = FakeGitHub(); self.run_at(gh, self.stopped(NOW, NOW - dt.timedelta(hours=8)), NOW)
        gh.issues[0]["thread"].append({"body": "ack", "author_association": "NONE", "created_at": "x"}); gh.issues[0]["comments"] = 1
        self.assertIsNone(S.Issues("o/r", "t", True, gh).load()["study-turnover"]["acknowledged"])

    def test_a_dry_run_writes_nothing(self):
        gh = FakeGitHub()
        ops, st = self.run_at(gh, self.stopped(NOW, NOW - dt.timedelta(hours=8)), NOW, live=False)
        self.assertEqual((ops, gh.issues), (["open"], []))
        self.assertEqual([p["method"] for p in st.planned], ["POST"]); self.assertTrue(all(m == "GET" for m, _ in gh.calls))

    def test_the_silent_primary_timer_is_seen_by_the_other_scheduler(self):
        """GitHub's own schedule runs watchdog.yml; it reads the arrivals from GitHub, not from the collector's stale report."""
        now = NOW + dt.timedelta(hours=2)
        d, c = look(world(), now, arrivals=ago(8))
        self.assertEqual(c["external-timer"]["state"], "stopped"); self.assertEqual(c["external-timer"]["owner"], "operator")
        gh = FakeGitHub(); self.run_at(gh, d, now)
        self.assertTrue(any("external timer: stopped" in i["title"] for i in gh.issues))
        wf = (ROOT / ".github/workflows/watchdog.yml").read_text()
        self.assertIn("schedule:", wf); self.assertIn("python service_status.py --notify", wf)
        self.assertIn("SERVICE_NOTIFY: ${{ vars.SERVICE_NOTIFY }}", wf)

    def test_the_december_outage_would_have_been_told_the_same_evening(self):
        """Nov 30 7:02 PM ET. Quarter-hourly looks at studies that stop: an incident opens within 90 minutes."""
        t0, first = dt.datetime(2026, 12, 1, 0, 15, tzinfo=UTC), None
        inc = {}
        for q in range(12):
            now = t0 + dt.timedelta(minutes=15 * q)
            doc = S.evaluate(edit(world(now), M, lambda d: d["studies"].update(paired=program(95, 95 - q, q, now, 15) if q else program(95, 95, 0, now, 15))).get, now)
            inc, ops = S.lifecycle(inc, doc, now)
            if ops and first is None:
                first = now
        self.assertLessEqual((first - t0).total_seconds(), 90 * 60)


class Budgets(unittest.TestCase):
    H4 = 4 * B.H

    def b(self, **k):
        a = dict(program="x", start_ms=0, now_ms=100 * self.H4, review_ms=1000 * self.H4, step_ms=self.H4, achieved=60, elapsed=100, share=0.8)
        return B.budget(**dict(a, **k))

    def test_arithmetic(self):
        r = self.b()
        self.assertEqual((r["needed"], r["remaining"], r["short"], r["affordable_misses"], r["state"]), (800, 900, 740, 160, "reachable"))
        self.assertEqual(self.b(review_ms=1000 * self.H4 + 1)["scheduled_to_review"], 1001)         # a slot opening before the boundary counts

    def test_unreachable_is_said_the_day_it_happens(self):
        self.assertEqual(self.b(achieved=0, elapsed=200, now_ms=200 * self.H4)["state"], "reachable")
        r = self.b(achieved=0, elapsed=201, now_ms=201 * self.H4)
        self.assertEqual((r["state"], r["affordable_misses"]), ("unreachable", -1))

    def test_reached_due_and_missed(self):
        self.assertEqual(self.b(share=None, count=60)["state"], "reached")
        self.assertEqual(self.b(share=None, count=60, now_ms=1000 * self.H4)["state"], "due")
        self.assertEqual(self.b(now_ms=1000 * self.H4)["state"], "missed")
        self.assertIsNone(self.b(review_ms=None, share=None, count=70)["affordable_misses"])

    def test_impossible_counts_are_refused(self):
        for k in ({"achieved": 101}, {"achieved": -1}, {"share": None}):
            with self.assertRaises(ValueError):
                self.b(**k)

    def test_the_repository_as_it_stands(self):
        rows = {r["program"]: r for r in B.budgets(ROOT, dt.datetime.now(UTC))}
        self.assertIn("turnover, 365-day review", rows)
        self.assertTrue(all(r["state"] in ("reached", "reachable", "unreachable", "due", "missed") for r in rows.values()))

    def test_no_negative_estimate(self):
        """"~-10 d" stood in the feasibility report from Dec 11."""
        d = F.build(ROOT)
        for s in d["streams"]:
            c = (s.get("time_to_checkpoint") or {}).get("central")
            self.assertTrue(c is None or c >= 0, s["id"])
        reached = F.reached("2026-09-26T04:00:00Z", 476, 420, 5.5)
        self.assertEqual(reached["about_utc"], "2026-12-11"); self.assertIn("pending", reached["review"])
        self.assertEqual(F._fmt_eta({"central": -3.0}), "already reached")
        self.assertNotIn("~-", F.markdown(d))


if __name__ == "__main__":
    unittest.main()
