"""RC1E, RC1D's successor for calendar coverage (repo 2.32.0, research_tools/range_rc1e.py). Offline.

What must hold: RC1E is a different contract with its own registration; the repository's registration accepts these
exact module bytes; a current calendar is never admitted before its retrieval or after 35 days; a decision whose
feature interval is not covered by every family is abstained, never forecast with "no release"; where the calendars
agree RC1E reproduces RC1D's events exactly (a control), and where they differ only the release terms differ; the
stream registers, confirms and is scored under RC1D's eligibility rule with its own files; RC1D's code is untouched.
Run: PYTHONDONTWRITEBYTECODE=1 python regression/test_range_rc1e.py
"""
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (str(ROOT / "desk"), str(ROOT)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
os.environ["RANGE_JOB_QUIET"] = "1"

import range_contract as C                      # noqa: E402
import range_job as J                           # noqa: E402
import range_model as R                         # noqa: E402
from research_tools import range_rc1e as E      # noqa: E402
from test_range_model import synth_bars         # noqa: E402

UTC = dt.timezone.utc
D_JAN5 = dt.datetime(2027, 1, 5, 16, tzinfo=UTC)          # the first decision whose RC1D release terms are wrong
D_DEC3 = dt.datetime(2026, 12, 3, 12, tzinfo=UTC)
PROD = {"event": "schedule", "run_id": "77", "code_commit": "abc", "production": True}


def fresh_overlay(retrieved="2026-12-30T15:00:00Z") -> bytes:
    doc = json.loads((ROOT / E.CURRENT_CALENDAR).read_text())
    doc["retrieved_utc"] = retrieved
    return json.dumps(doc, indent=1).encode()


def dvol_rows(bars, level=40.0):
    t0, t1 = R._t(bars[0]["open_utc"]), R._t(bars[-1]["close_utc"])
    out, t = [], t0
    while t < t1:
        out.append({"open_utc": R._iso(t), "available_at_utc": R._iso(t + dt.timedelta(hours=1)), "dvol": level})
        t += dt.timedelta(hours=1)
    return out


def bars_to(decision, n=1500, seed=31):
    return synth_bars(n, seed, 0.95, start=decision - dt.timedelta(hours=4 * n))


class Clock:
    def __init__(self, t):
        self.t = C.ms(t)

    def __call__(self):
        return self.t


class Contract(unittest.TestCase):
    def test_a_new_contract_that_names_its_predecessor(self):
        self.assertTrue(E.CONTRACT_ID.startswith("RC1E/contract-rc1e-1.0.0/"))
        self.assertNotIn(E.CONTRACT_ID, C.READ_COMPATIBLE | C.FIT_COMPATIBLE)
        s, d = E.spec(), C.spec("RC1D")
        self.assertEqual(s["successor_of"], C.contract_id("RC1D"))
        same = {"target", "features", "point", "quantiles", "baseline", "coherence", "losses", "splits",
                "model_spec_sha256", "selected", "window"}
        self.assertEqual({k: s[k] for k in same}, {k: d[k] for k in same})
        self.assertNotEqual(s["input_cutoff"], d["input_cutoff"])

    def test_the_registration_accepts_these_exact_bytes(self):
        ok, why = E.registered_ok(ROOT)
        self.assertTrue(ok, why)
        reg = E.registration(ROOT)
        self.assertEqual(reg["predecessor"]["contract_id"], C.contract_id("RC1D"))

    def test_the_successor_lives_outside_the_frozen_identity(self):
        self.assertFalse(str(Path(E.__file__).resolve()).startswith(str((ROOT / "desk").resolve())))
        self.assertEqual(hashlib.sha256((ROOT / E.FROZEN_CALENDAR).read_bytes()).hexdigest(), E.FROZEN_CALENDAR_SHA)


class Calendar(unittest.TestCase):
    def test_an_overlay_is_never_admitted_before_its_retrieval(self):
        cal = E.calendar_at(dt.datetime(2026, 12, 20, tzinfo=UTC), E.frozen_bytes(ROOT), [fresh_overlay()])
        self.assertEqual(cal["admitted"], [])
        ok, why = E.covered(cal["merged"], dt.datetime(2026, 12, 20, tzinfo=UTC), dt.datetime(2026, 12, 23, tzinfo=UTC))
        self.assertFalse(ok)
        self.assertIn("future-retrieved", why)

    def test_an_expired_overlay_leaves_the_window_unknown(self):
        cal = E.calendar_at(D_JAN5, E.frozen_bytes(ROOT), [fresh_overlay("2026-11-30T00:30:00Z")])
        a, b = E.feature_interval(D_JAN5, D_JAN5 + dt.timedelta(minutes=3))
        ok, why = E.covered(cal["merged"], a, b)
        self.assertFalse(ok)
        self.assertIn("stale", why)

    def test_a_fresh_overlay_covers_and_carries_the_jan_8_payrolls(self):
        cal = E.calendar_at(D_JAN5, E.frozen_bytes(ROOT), [fresh_overlay()])
        a, b = E.feature_interval(D_JAN5, D_JAN5 + dt.timedelta(minutes=3))
        self.assertEqual(E.covered(cal["merged"], a, b), (True, None))
        self.assertIn(dt.datetime(2027, 1, 8, 13, 30, tzinfo=UTC), cal["releases"])

    def test_inside_frozen_coverage_the_calendar_is_the_frozen_one(self):
        cal = E.calendar_at(D_DEC3, E.frozen_bytes(ROOT), E.overlay_bytes(ROOT))
        frozen = J.calendar()[0]
        cut = D_DEC3 + dt.timedelta(days=4)
        self.assertEqual([t for t in cal["releases"] if t < cut], [t for t in frozen if t < cut])

    def test_a_frozen_calendar_with_other_bytes_is_refused(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "desk").mkdir()
            (tmp / E.FROZEN_CALENDAR).write_bytes((ROOT / E.FROZEN_CALENDAR).read_bytes() + b"\n")
            with self.assertRaises(RuntimeError):
                E.frozen_bytes(tmp)
        finally:
            shutil.rmtree(tmp)


class Build(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fit, cls.fsha = J.load_fit(ROOT, dt.datetime(2026, 12, 1, tzinfo=UTC))

    def build_both(self, decision, overlays):
        bars = bars_to(decision, 400)
        dv = dvol_rows(bars)
        prep = decision + dt.timedelta(minutes=3)
        cal = E.calendar_at(decision, E.frozen_bytes(ROOT), overlays)
        _, _, d_docs = J.build(bars, dv, self.fit, self.fsha, prep, {"t": "x"}, cal=J.calendar())
        e_fit = dict(self.fit, contract=E.CONTRACT_ID)
        _, _, e_docs = E.build(bars, dv, e_fit, self.fsha, prep, {"t": "x"}, cal)
        return {d["id"][len("range-rc1d-"):]: d for d in d_docs}, {e["id"][len("range-rc1e-"):]: e for e in e_docs}

    def test_control_where_calendars_agree_rc1e_reproduces_rc1d(self):
        d, e = self.build_both(D_DEC3, E.overlay_bytes(ROOT))
        for k in d:
            self.assertEqual(d[k]["events"], e[k]["events"], k)
            self.assertEqual((d[k]["start_utc"], d[k]["horizon_utc"]), (e[k]["start_utc"], e[k]["horizon_utc"]))
            self.assertEqual(e[k]["contract"], E.CONTRACT_ID)

    def test_jan_5_only_the_windows_holding_the_payrolls_change(self):
        jan5 = D_JAN5.replace(year=2027)
        d, e = self.build_both(jan5, [fresh_overlay()])
        k72 = f"72h-{jan5:%Y%m%dT%H%MZ}"
        self.assertNotEqual(d[k72]["events"][0]["point"], e[k72]["events"][0]["point"])
        self.assertIn("2027-01-08T13:30:00Z", e[k72]["event_regime"])
        self.assertIn("calendar coverage ends", d[k72]["event_regime"])
        k4 = f"4h-{jan5:%Y%m%dT%H%MZ}"
        self.assertEqual(d[k4]["events"], e[k4]["events"])          # no release within 4h either way


class Stream(unittest.TestCase):
    """forecast -> confirm -> score in a temporary repository, with RC1D's registration library and scorer."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for rel in (E.FROZEN_CALENDAR, E.CURRENT_CALENDAR, E.REGISTRATION):
            (self.tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, self.tmp / rel)
        for d in ("registry", "state"):
            (self.tmp / d).mkdir(exist_ok=True)
        self.bars = bars_to(D_JAN5, 1500)
        self.dvol = dvol_rows(self.bars)
        m0 = dt.datetime(2027, 1, 1, tzinfo=UTC)
        hist = ([b for b in self.bars if R._t(b["open_utc"]) < m0], [r for r in self.dvol if R._t(r["open_utc"]) < m0])
        J.refit(now=m0, base=self.tmp, history=hist)
        E.refit(now=m0, base=self.tmp, history=hist, overlays=[fresh_overlay()])

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def forecast(self, overlays, decision=D_JAN5):
        now = decision + dt.timedelta(minutes=2)
        return E.forecast(now=now, base=self.tmp, bars=self.bars, dvol=self.dvol, clock=Clock(now), run=PROD,
                          sources={"bars": "synthetic"}, overlays=overlays)

    def test_the_fit_matches_rc1d_while_the_calendars_agree(self):
        doc = json.loads(E.fit_path(dt.datetime(2027, 1, 1, tzinfo=UTC), self.tmp).read_text())
        self.assertTrue(doc["rc1d_fit"]["identical_coefficients"])
        self.assertEqual(doc["contract"], E.CONTRACT_ID)

    def test_an_uncovered_decision_is_abstained_and_never_retried(self):
        state, ids = self.forecast([fresh_overlay("2026-11-30T00:30:00Z")])
        self.assertEqual((state, ids), ("abstained", []))
        rows = J._rows(self.tmp, E.ATTEMPTS)
        self.assertEqual(rows[-1]["state"], "abstained")
        self.assertIn("stale", rows[-1]["reason"])
        self.assertFalse((self.tmp / "state/forecast_manifest.json").exists()
                         and any(k.startswith(E.ID_PREFIX) for k in json.loads((self.tmp / "state/forecast_manifest.json").read_text())))
        with self.assertRaises(J.AttemptRefused):
            self.forecast([fresh_overlay()])

    def test_register_confirm_and_score_under_rc1d_eligibility(self):
        import scoring
        state, ids = self.forecast([fresh_overlay()])
        self.assertEqual(state, "frozen")
        man = json.loads((self.tmp / "state/forecast_manifest.json").read_text())
        for i in ids:
            self.assertTrue(i.startswith(E.ID_PREFIX))
            self.assertEqual(man[i]["contract"], E.CONTRACT_ID)
            self.assertTrue(man[i]["attempt"].startswith("rc1e:"))
        self.assertTrue(list((self.tmp / E.CALENDARS).glob("*.json")), "the admitted overlay is retained")
        self.assertEqual(E.replay(ids[0], self.tmp)["_replay"]["comparison"], "exact")
        start = R._t(json.loads((self.tmp / f"registry/{ids[0]}.json").read_text())["start_utc"])
        rows = E.confirm(base=self.tmp, clock=lambda: C.ms(start) - 60_000, run=PROD,
                         remote=lambda: ("c0ffee", man))
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]["eligible"])
        self.assertFalse((self.tmp / "state/range_publications.jsonl").exists(), "RC1D's publication log untouched")
        pub = E.publications(self.tmp)[man[ids[0]]["attempt"]]
        for i in ids:
            doc = json.loads((self.tmp / f"registry/{i}.json").read_text())
            self.assertEqual(E.validate(doc, i, man[i], pub), [])
        after = C.ms(D_JAN5 + dt.timedelta(days=4))

        def fetch(a, b):
            out, t, p = [], a, 60000.0
            while t < b:
                out.append((t, p * 1.001, p * 0.999, p))
                t += 60_000
            return out
        _, new, pending, alerts = scoring.score_registry(self.tmp, after, "test", fetch=fetch)
        got = {r["id"]: r["status"] for r in new}
        self.assertEqual(set(got), set(ids))
        self.assertEqual(set(got.values()), {"scored"}, alerts)

    def test_without_a_confirmation_the_generic_scorer_does_not_score_rc1e(self):
        import scoring
        state, ids = self.forecast([fresh_overlay()])
        after = C.ms(D_JAN5 + dt.timedelta(days=4))
        calls = []
        _, new, _, _ = scoring.score_registry(self.tmp, after, "test", fetch=lambda a, b: calls.append(a) or [])
        self.assertEqual({r["status"] for r in new if r["id"] in ids}, {"publication unconfirmed — not scored"})
        self.assertEqual(calls, [])

    def test_a_relabelled_rc1d_record_is_not_rc1e(self):
        state, ids = self.forecast([fresh_overlay()])
        man = json.loads((self.tmp / "state/forecast_manifest.json").read_text())
        doc = json.loads((self.tmp / f"registry/{ids[0]}.json").read_text())
        self.assertTrue(E.validate(dict(doc, contract=C.contract_id("RC1D")), ids[0], man[ids[0]]))
        self.assertTrue(E.validate(doc, ids[0], dict(man[ids[0]], attempt="2027-01-05T16:00:00Z#77")))
        self.assertTrue(E.validate(dict(doc, id="range-rc1d-" + ids[0][len(E.ID_PREFIX):])))

    def test_an_unregistered_module_refuses_to_forecast(self):
        reg = json.loads((self.tmp / E.REGISTRATION).read_text())
        reg["modules"] = [{"version": "x", "sha256": "0" * 64}]
        (self.tmp / E.REGISTRATION).write_text(json.dumps(reg))
        with self.assertRaises(SystemExit):
            self.forecast([fresh_overlay()])


class Frozen(unittest.TestCase):
    def test_rc1d_code_and_the_frozen_calendar_are_unchanged_on_this_branch(self):
        try:
            out = subprocess.run(["git", "diff", "--name-only", "origin/main...HEAD", "--", "desk/"], cwd=ROOT,
                                 capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            raise unittest.SkipTest("git unavailable")
        if out.returncode != 0:
            raise unittest.SkipTest("no origin/main to compare with")
        self.assertEqual(out.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
