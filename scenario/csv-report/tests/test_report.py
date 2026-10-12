"""Application checks that are executed by the local job reproduction."""

import unittest
from pathlib import Path

from report import summarise


class ReportTests(unittest.TestCase):
    def test_totals(self):
        result = summarise(Path(__file__).resolve().parents[1] / "config.json")
        self.assertEqual(result, {"rows": 3, "items": 6, "total": "13.00"})


if __name__ == "__main__":
    unittest.main()
