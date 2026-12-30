import tempfile
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import grocery_list


class GroceryListTests(unittest.TestCase):
    def test_missing_file_starts_with_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(grocery_list, "DATA_FILE", Path(folder) / "items.json"):
                self.assertEqual(grocery_list.load_items(), [])

    def test_items_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "items.json"
            with patch.object(grocery_list, "DATA_FILE", path):
                grocery_list.save_items(["Milk", "Apples"])
                self.assertEqual(grocery_list.load_items(), ["Milk", "Apples"])

    def test_invalid_json_shape_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "items.json"
            path.write_text('{"item": "Milk"}', encoding="utf-8")
            with patch.object(grocery_list, "DATA_FILE", path):
                with self.assertRaises(ValueError):
                    grocery_list.load_items()

    def test_cli_adds_and_shows_item(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "items.json"
            output = StringIO()
            with patch.object(grocery_list, "DATA_FILE", path), \
                    patch("builtins.input", side_effect=["add", "Oats", "show", "exit"]), \
                    patch("sys.stdout", output):
                grocery_list.main()
                saved_items = grocery_list.load_items()
            self.assertIn("- Oats", output.getvalue())
            self.assertEqual(saved_items, ["Oats"])


if __name__ == "__main__":
    unittest.main()
