"""The Dec 1 2026 cutover of the five Binance 5-minute series to daily files, end to end (repo 2.31.0, Nov 29
review D1). The collector writes through its own fetch and append path; the study reader, the feature panel and the
post-cutover check read the result. A monthly-only layout of the same rows is the control: every reader must return
the same rows, the same availability clocks and the same panel either way."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import collector
import schema
import storage
from lab.data import Store
from research_tools import panel
from scripts import check_series_cutover as C

M5 = 5 * schema.MINUTE
H = schema.H
CUT = schema.ms("2026-12-01T00:00:00Z")
FIELDS = {"binance_globalLongShortAccountRatio_5m": ("globalLongShortAccountRatio", ["longAccount", "shortAccount", "longShortRatio"]),
          "binance_topLongShortAccountRatio_5m": ("topLongShortAccountRatio", ["longAccount", "shortAccount", "longShortRatio"]),
          "binance_topLongShortPositionRatio_5m": ("topLongShortPositionRatio", ["longAccount", "shortAccount", "longShortRatio"]),
          "binance_openInterestHist_5m": ("openInterestHist", ["sumOpenInterest", "sumOpenInterestValue"]),
          "binance_takerlongshortRatio_5m": ("takerlongshortRatio", ["buySellRatio", "buyVol", "sellVol"])}
FIRST = CUT - 2 * H
MISSING = {CUT - 2 * M5, CUT + M5}                    # 23:50 Nov 30 and 00:05 Dec 1 never published
STAMPS = [t for t in range(FIRST, CUT + 2 * H, M5) if t not in MISSING]


def setUpModule():
    collector.DEADLINE = time.monotonic() + collector.RUN_BUDGET_S


def fake(name, fields, stamps):
    """The futures/data endpoint: snapshot series filter endTime on the stamp, the taker (interval) series on the
    interval close (measured 2026-09-22, collector.binance_futures_data)."""
    interval = schema.SERIES_KIND.get(name, "interval") == "interval"

    def get(url, **_):
        end = int(url.split("endTime=")[1])
        keep = [t for t in stamps if (t + M5 - 1 < end if interval else t <= end)]
        return [dict({"timestamp": t}, **{f: str(1 + (t // M5) % 7) for f in fields}) for t in keep][-500:], None
    return get


def collect(tmp, name, nows, ck=None, daily_from=None):
    ep, fields = FIELDS[name]
    with patch.object(collector, "SERIES_DAILY_FROM_MS", daily_from or collector.SERIES_DAILY_FROM_MS):
        for now in nows:
            with patch.object(collector, "BASE", tmp), patch.object(collector, "NOW", now), \
                 patch.object(collector.time, "time", lambda now=now: now / 1000 + 1), \
                 patch.object(collector, "get", side_effect=fake(name, fields, [t for t in STAMPS if t <= now - M5])):
                rows, err, _ = collector.binance_futures_data(name, ep, "5m", fields, ck)
                assert err is None, err
                if rows:
                    collector.append_rows(f"series/{name}", rows, partition=collector.series_partition(name))
                    ck = rows[-1]["t"]
    return ck


NOWS = [FIRST + 20 * schema.MINUTE + k * 15 * schema.MINUTE for k in range(16)]          # every 15 min to 02:05Z


class Cutover(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.split, cls.flat = tempfile.mkdtemp(), tempfile.mkdtemp()
        for name in FIELDS:
            collect(cls.split, name, NOWS)
            collect(cls.flat, name, NOWS, daily_from=schema.ms("2099-01-01T00:00:00Z"))   # control: monthly only

    def test_every_series_splits_at_the_boundary_with_one_row_per_stamp(self):
        for name in FIELDS:
            folder = Path(self.split) / "data/series" / name
            self.assertEqual(sorted(p.name for p in folder.glob("*.jsonl")), ["2026-11.jsonl", "2026-12-01.jsonl"], name)
            nov = [r["t"] for r in storage.read_rows(folder / "2026-11.jsonl")]
            dec = [r["t"] for r in storage.read_rows(folder / "2026-12-01.jsonl")]
            self.assertEqual(nov[-1], CUT - M5, name)                      # the last November row is 23:55Z
            self.assertEqual(dec[0], CUT, name)                            # the first December row is 00:00Z
            self.assertTrue(all(t < CUT for t in nov) and all(t >= CUT for t in dec), name)
            self.assertEqual(len(nov + dec), len(set(nov + dec)), name)

    def test_the_study_reader_returns_the_same_rows_and_clocks_as_a_monthly_layout(self):
        for name in FIELDS:
            cut = NOWS[-1] + H
            a = Store(self.split, cutoff=cut).series(name)
            b = Store(self.flat, cutoff=cut).series(name)
            self.assertEqual([(r["t"], r["f"], r["avail"]) for r in a], [(r["t"], r["f"], r["avail"]) for r in b], name)
            for r in a:                                                  # availability is the stamp's rule, not the file's
                self.assertEqual(r["avail"], max(r["observed_at"], schema.known_time(name, r["t"])))

    def test_a_feature_panel_spanning_both_files_is_identical(self):
        cut = NOWS[-1] + H
        pa = panel.build(Store(self.split, cutoff=cut), FIRST, CUT + 2 * H)
        pb = panel.build(Store(self.flat, cutoff=cut), FIRST, CUT + 2 * H)
        self.assertEqual(pa["rows"], pb["rows"])
        self.assertGreater(len(pa["rows"]), 0)

    def test_gaps_are_surfaced_by_the_check_not_hidden_by_the_split(self):
        out = C.run(self.split, NOWS[-1])
        self.assertEqual(out["state"], "gaps")
        for s in out["series"]:
            self.assertEqual(s["problems"], [])
            self.assertEqual(s["gaps_utc"], ["2026-11-30T23:50:00Z", "2026-12-01T00:05:00Z"])
            self.assertEqual(s["last_monthly_row"]["t_utc"], "2026-11-30T23:55:00Z")
            self.assertEqual(s["first_daily_row"]["t_utc"], "2026-12-01T00:00:00Z")

    def test_a_restart_re_reads_and_re_collects_without_new_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in FIELDS:
                collect(tmp, name, NOWS)
            before = {n: sorted((p.name, p.read_bytes()) for p in (Path(tmp) / "data/series" / n).glob("*.jsonl")) for n in FIELDS}
            for name in FIELDS:                                          # a restart: no checkpoint, full re-fetch
                collect(tmp, name, NOWS[-2:], ck=None)
            after = {n: sorted((p.name, p.read_bytes()) for p in (Path(tmp) / "data/series" / n).glob("*.jsonl")) for n in FIELDS}
            self.assertEqual(before, after)
            for name in FIELDS:                                          # two fresh readers agree
                self.assertEqual(Store(tmp, cutoff=NOWS[-1] + H).series(name), Store(tmp, cutoff=NOWS[-1] + H).series(name))

    def test_a_late_november_row_after_the_cutover_goes_to_the_monthly_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "binance_openInterestHist_5m"
            with patch.object(collector, "BASE", tmp):
                collector.append_rows(f"series/{name}", [{"t": CUT + M5, "f": {"x": 2}, "r": "b"},
                                                         {"t": CUT - M5, "f": {"x": 1}, "r": "a"}],
                                      partition=collector.series_partition(name))
            folder = Path(tmp) / "data/series" / name
            self.assertEqual([r["t"] for r in storage.read_rows(folder / "2026-11.jsonl")], [CUT - M5])
            self.assertEqual([r["t"] for r in storage.read_rows(folder / "2026-12-01.jsonl")], [CUT + M5])

    def test_the_check_flags_a_misfiled_row_and_a_missing_daily_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = list(FIELDS)[0]
            collect(tmp, name, NOWS[:6])                                 # stops before the cutover
            st = C.inspect(tmp, name, CUT + 60 * schema.MINUTE)
            self.assertEqual(st["state"], "missing-daily")
            self.assertEqual(C.inspect(tmp, name, CUT + 10 * schema.MINUTE)["state"], "pending")
            folder = Path(tmp) / "data/series" / name
            rows = storage.read_rows(folder / "2026-11.jsonl")
            with open(folder / "2026-11.jsonl", "a") as f:                # a row stamped after the cutover
                f.write(json.dumps(dict(rows[-1], t=CUT + 3 * M5)) + "\n")
            bad = C.inspect(tmp, name, CUT + 60 * schema.MINUTE)
            self.assertEqual(bad["state"], "failed")
            self.assertTrue(any("belongs in 2026-12-01.jsonl" in p for p in bad["problems"]))


if __name__ == "__main__":
    unittest.main()
