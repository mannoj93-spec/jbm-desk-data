"""Production test gates must survive the 1st of the month (repo 2.32.1; docs/incidents/2026-12-01-market-studies-gate.md).
The rehearsal tool is itself tested: a planted test that pins "the newest refit month" - the shape of the Dec 1 2026
failure - passes today and must fail in the rehearsal. The full set of gates runs as its own CI step."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

from scripts import rehearse_month_boundary as M

ROOT = Path(__file__).resolve().parents[1]
PLANTED = '''import json, unittest
from pathlib import Path
import range_source_repair as R
class Pin(unittest.TestCase):
    def test_newest_month(self):
        months = [R.J.read_blob(p)[1]["month"] for p in (R.ROOT/"desk/inputs/refit").glob("*.json.gz")]
        self.assertEqual(max(months), %r)
'''


class MonthBoundary(unittest.TestCase):
    def test_every_production_test_command_is_found(self):
        cmds = M.commands()
        self.assertEqual({wf for wf, _, _ in cmds}, set(M.WORKFLOWS))
        for wf in M.WORKFLOWS:
            text = (ROOT / ".github/workflows" / wf).read_text()
            ran = " ".join(" ".join(a) for w, _, a in cmds if w == wf)
            for name in set(re.findall(r"\btest_\w+", "\n".join(x for x in text.splitlines() if not x.strip().startswith("#")))):
                self.assertIn(name, ran, f"{wf} runs {name}, the rehearsal does not")

    def test_the_studies_gate_holds_no_test_of_the_range_jobs_files(self):
        gate = next(a for wf, _, a in M.commands() if wf == "market-studies.yml")
        self.assertNotIn("regression.test_research_repairs", gate)
        self.assertFalse([x for x in gate if "SourceRepair" in x])

    def test_the_studies_gate_passes_next_month_and_a_pinned_month_does_not(self):
        gate = next(c for c in M.commands() if c[0] == "market-studies.yml")
        newest = max(p.stem for p in (ROOT / "desk/fits").glob("20??-??.json"))
        code = PLANTED % newest

        def plant(dest):
            (dest / "regression/test_planted_pin.py").write_text(code)
        res = M.rehearse([gate, ("planted", ".", ["-m", "unittest", "regression.test_planted_pin"])], prepare=plant)
        by = {wf: rc for wf, _, rc, _ in res["results"]}
        self.assertEqual(by["market-studies.yml"], 0, res["results"][0][3])
        self.assertNotEqual(by["planted"], 0)                                  # control: the rehearsal can fail
        self.assertGreater(res["month"], newest)

    def test_the_checkout_is_not_touched(self):
        before = subprocess.run(["git", "status", "--porcelain", "desk"], cwd=ROOT, capture_output=True, text=True).stdout
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            month = M.build(Path(d))
            self.assertTrue((Path(d) / f"desk/fits/{month}.json").exists())
        self.assertFalse((ROOT / f"desk/fits/{month}.json").exists())
        after = subprocess.run(["git", "status", "--porcelain", "desk"], cwd=ROOT, capture_output=True, text=True).stdout
        self.assertEqual(before, after)

    def test_december_rolls_into_january(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "desk/fits").mkdir(parents=True)
            for m, want in (("2026-11", "2026-12"), ("2026-12", "2027-01")):
                (Path(d) / f"desk/fits/{m}.json").write_text("{}")
                self.assertEqual(M.next_month(Path(d)), want)


if __name__ == "__main__":
    unittest.main()
