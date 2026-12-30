import unittest
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_decimal_addition(self):
        self.assertEqual(calculate(Decimal("0.1"), "+", Decimal("0.2")), Decimal("0.3"))

    def test_division_by_zero_is_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(Decimal("1"), "/", Decimal("0"))

    def test_invalid_operator_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(Decimal("1"), "%", Decimal("2"))

    def test_non_finite_numbers_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate(Decimal("NaN"), "+", Decimal("2"))

    def test_cli_calculates_and_exits(self):
        from calculator import main

        output = StringIO()
        with patch("builtins.input", side_effect=["1.25", "+", "2.50", "n"]), \
                patch("sys.stdout", output):
            main()
        self.assertIn("Result: 3.75", output.getvalue())


if __name__ == "__main__":
    unittest.main()
