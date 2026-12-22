"""The 4-hour range comparison as the Dec 21 2026 external audit read it: a fixed reproducibility check on the score ledger."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import range_evidence as V                               # noqa: E402


class Audit(unittest.TestCase):
    def test_the_audit_reading_is_reproduced(self):
        rows = [r for r in V.load((ROOT / "registry/scores.jsonl").read_text().splitlines(), "4h") if r["d"].isoformat() < "2026-12-21T17"]
        rows = V.windows(rows, ROOT, "4h")
        a, d = V.compare(rows), V.compare(V.disjoint(rows))
        self.assertEqual((a["n"], a["lower_error_pct"]), (475, 18.51)); self.assertEqual((d["n"], d["lower_error_pct"]), (424, 17.47))
        self.assertLess(a["ci95_blocks_of_42"][1], 0)

    def test_labels(self):
        self.assertIn("EXPLORATORY", V.__doc__); self.assertIn("not a direction", V.__doc__.lower())

    def test_disjoint_by_earliest_finish(self):
        w = lambda a, b: {"start": f"2026-01-01T{a:02d}", "end": f"2026-01-01T{b:02d}"}      # noqa: E731
        self.assertEqual(V.disjoint([w(0, 9), w(1, 3), w(3, 5), w(4, 8)]), [w(1, 3), w(3, 5)])


if __name__ == "__main__":
    unittest.main()
