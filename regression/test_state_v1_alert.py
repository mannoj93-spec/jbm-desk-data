"""State v1 abstentions are a warning only when every affected slot was a documented, on-time v1 abstention AND
state-v2 made an eligible forecast in that exact slot (market_study_ops, repo 2.31.0; Nov 29 review D3; first
proposed in draft PR #69 as 2.30.13). Everything else about state v1 still alerts."""
import time
import unittest
from pathlib import Path
from unittest import mock

import market_study_ops as M
import schema

ROOT = Path(M.__file__).resolve().parent


def opp(slot, state="abstained", recorded=True, on_time=True):
    return {"slot": slot, "state": state, "recorded": recorded, "forecast_state": state if recorded else None,
            "recorded_on_time": on_time if recorded else None}


class Superseded(unittest.TestCase):
    def test_on_time_abstentions_covered_slot_by_slot_by_v2_are_a_warning(self):
        self.assertTrue(M.state_v1_superseded([opp(1), opp(2)], {1, 2, 3}))

    def test_anything_else_still_alerts(self):
        v2 = {1, 2, 3}
        self.assertFalse(M.state_v1_superseded([], v2))                                    # nothing missed
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2, "no-run", recorded=False)], v2))   # v1 writer missing
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2, on_time=False)], v2))      # v1 recorded it late
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2, on_time=None)], v2))       # timeliness unknown
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2, "late-publication")], v2))  # not an abstention
        self.assertFalse(M.state_v1_superseded([opp(1), opp(4)], v2))                       # v2 missed one slot
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2)], None))                     # v2 unreadable / paused
        self.assertFalse(M.state_v1_superseded([opp(1), opp(2)], set()))                    # v2 forecast nothing

    def test_only_the_state_study_can_be_excused_and_the_alert_text_is_unchanged(self):
        src = Path(M.__file__).read_text()
        self.assertEqual(src.count("if kind == 'state' and state_v1_superseded("), 1)
        self.assertIn("out['alerts'].append(f'{kind}: {n} consecutive closed opportunities missed')", src)

    def test_counts_are_displayed_separately(self):
        rows = [opp(1), opp(2, on_time=False), dict(opp(3, "ready"), eligible_forecast=True),
                opp(4, "no-run", recorded=False)]
        for r in rows:
            r.setdefault("eligible_forecast", False)
        s = M.study_coverage(rows, [], 0)
        self.assertEqual((s["scheduled"], s["recorded"], s["recorded_on_time"], s["abstained"], s["eligible_forecasts"]),
                         (4, 3, 2, 2, 1))


class Credential(unittest.TestCase):
    def test_unrecorded_expiry_and_rotation_stay_unknown(self):
        t = M.timer_credential(ROOT, int(time.time() * 1000))
        self.assertEqual((t["expiry_state"], t["rotation_check"]), ("unknown", "unknown"))
        self.assertNotIn("token", {k for k in t if k != "source"})

    def test_a_recorded_expiry_is_reported_as_status_only(self):
        import health as H
        with mock.patch.object(H, "timer_token", return_value={"state": "expiring", "expires_utc": "2026-12-20T00:00:00Z",
                                                               "days_left": 19.4}):
            t = M.timer_credential(ROOT, int(time.time() * 1000))
        self.assertEqual((t["expiry_state"], t["expires_utc"]), ("expiring", "2026-12-20T00:00:00Z"))


class ReplayNov30(unittest.TestCase):
    """The red dispatcher run 46336428118 (2026-11-30T01:42:03Z, 8:42 PM ET Nov 29): dispatch and service-watch
    succeeded; study-watch alerted 'state: 4 consecutive closed opportunities missed' while state-v2 had 24/24
    eligible. Replayed on this checkout's records at that instant."""
    NOW = schema.ms("2026-11-30T01:43:00Z")

    def test_the_four_abstentions_become_a_warning_and_nothing_else_moves(self):
        try:
            out = M.build(ROOT, self.NOW)
        except Exception as exc:                                       # records absent in a partial checkout
            raise unittest.SkipTest(f"records unavailable: {type(exc).__name__}")
        st = out["studies"].get("state")
        if not st or st.get("consecutive_misses", 0) < 2:
            raise unittest.SkipTest("the Nov 30 records are not in this checkout")
        missed = st["opportunities"][-st["active_consecutive_misses"]:]
        self.assertTrue(all(x["forecast_state"] == "abstained" and x["recorded_on_time"] for x in missed))
        self.assertNotIn("state: 4 consecutive closed opportunities missed", out["alerts"])
        self.assertTrue(any(w.startswith("state: 4 consecutive closed opportunities abstained on time") for w in out["warnings"]))
        self.assertEqual(st["eligible_forecasts"], 7)                    # nothing credited to v1
        self.assertEqual(st["abstained"], 17)
        with mock.patch.object(M, "state_v2_eligible_slots", return_value=None):      # v2 unreadable: alert again
            self.assertIn("state: 4 consecutive closed opportunities missed", M.build(ROOT, self.NOW)["alerts"])
        drop = {missed[-1]["slot"]}
        real = M.state_v2_eligible_slots(ROOT)
        with mock.patch.object(M, "state_v2_eligible_slots", return_value=real - drop):  # v2 missing one slot
            self.assertIn("state: 4 consecutive closed opportunities missed", M.build(ROOT, self.NOW)["alerts"])


if __name__ == "__main__":
    unittest.main()
