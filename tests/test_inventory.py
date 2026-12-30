import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
COLORS = ("⚪", "🟡", "🔵", "🟢", "🔴", "⚫")


class InventoryTests(unittest.TestCase):
    def test_piers_inventory(self):
        text = (ROOT / "channels/piers-22/catalogue.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| `([a-z0-9_.-]+)` \| (.*)$", text, re.M)
        self.assertEqual(len(rows), len({key for key, _ in rows}))
        summary = re.search(r"Entrées brutes de l’union \(dont un agrégateur\) \| (\d+)", text)
        self.assertIsNotNone(summary)
        self.assertEqual(len(rows), int(summary.group(1)))
        for key, row in rows:
            status = row.rstrip().rstrip("|").rstrip().rsplit(" | ", 1)[-1]
            self.assertTrue(status.startswith(COLORS), key)
            self.assertIn("<br>Imports :", row, key)


if __name__ == "__main__":
    unittest.main()
