import tempfile
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import finance_tracker


class FinanceTrackerTests(unittest.TestCase):
    def test_amount_is_rounded_to_cents(self):
        self.assertEqual(str(finance_tracker.parse_amount("12.345")), "12.35")

    def test_non_positive_or_non_numeric_amount_is_rejected(self):
        for raw in ("0", "-1", "not money", "NaN"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    finance_tracker.parse_amount(raw)

    def test_expenses_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            expenses = [{"amount": "4.50", "category": "Food", "date": "2026-12-30"}]
            with patch.object(finance_tracker, "DATA_FILE", path):
                finance_tracker.save_expenses(expenses)
                self.assertEqual(finance_tracker.load_expenses(), expenses)

    def test_cli_adds_and_totals_an_expense(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            answers = ["1", "8.75", "Food", "3", "4"]
            output = StringIO()
            with patch.object(finance_tracker, "DATA_FILE", path), \
                    patch("builtins.input", side_effect=answers), \
                    patch("sys.stdout", output):
                finance_tracker.main()
                saved_expenses = finance_tracker.load_expenses()
            self.assertIn("Total spending: $8.75", output.getvalue())
            self.assertEqual(saved_expenses[0]["category"], "Food")


if __name__ == "__main__":
    unittest.main()
