"""The calendar shadow (repo 2.31.0; Nov 29 2026 review D2): the shadow consumer is byte-identical to the package's
desk_calendar, reads the frozen CSV only at its release hash, never admits the current overlay before its retrieval
time, and agrees with every registered forecast window inside coverage."""
import datetime as dt
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research_tools import release_calendar as K
from scripts import calendar_shadow as S

ROOT = Path(__file__).resolve().parents[1]
UTC = dt.timezone.utc
PACKAGE_DESK_CALENDAR_SHA = "12452e0117a848d7"          # first 16 hex of desk_calendar.py in package 12.4.27


class Shadow(unittest.TestCase):
    def test_the_shadow_consumer_is_the_package_module(self):
        sha = hashlib.sha256((ROOT / "research_tools/release_calendar.py").read_bytes()).hexdigest()
        self.assertEqual(sha[:16], PACKAGE_DESK_CALENDAR_SHA)
        self.assertEqual(K.VERSION, "calendar-1.0.0")

    def test_the_overlay_is_never_used_before_its_retrieval(self):
        m, cals = S.calendars_at(dt.datetime(2026, 11, 20, tzinfo=UTC))
        self.assertTrue(all(v["state"] == "future-retrieved" for v in cals[1]["families"].values()))
        self.assertEqual(K.window(m, "2026-12-16T00:25:00Z", "2026-12-19T00:25:00Z")["state"], "unknown")

    def test_registered_windows_agree_inside_coverage(self):
        c = S.compare(dt.datetime(2026, 11, 20, tzinfo=UTC))
        if sum(c["counts"].values()) == 0:
            raise unittest.SkipTest("no registered forecasts in this checkout")
        self.assertEqual(c["counts"]["disagree"], 0, c["differences"][:3])

    def test_the_first_window_whose_release_terms_would_be_wrong(self):
        # Repo 2.32.1: asked with the overlay as it was retrieved on Nov 30, so re-verifying the shipped file (Dec 21,
        # and every month after) does not change what this test asks.
        doc = json.loads(S.CURRENT.read_text())
        doc["retrieved_utc"] = "2026-11-30T00:30:00Z"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "current_calendar.json"
            p.write_text(json.dumps(doc))
            with patch.object(S, "CURRENT", p):
                fwd = S.ahead(dt.datetime(2026, 11, 30, 14, tzinfo=UTC), 45)
        first = next(x for x in fwd if x["features_differ"])
        self.assertEqual((first["decision_utc"], first["horizon"], first["shadow_events"]),
                         ("2027-01-05T16:00:00Z", "72h", ["2027-01-08T13:30:00Z"]))


if __name__ == "__main__":
    unittest.main()
