import tempfile
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import contact_list


class ContactListTests(unittest.TestCase):
    def test_names_are_found_without_case_sensitivity(self):
        self.assertEqual(contact_list.find_name({"Alex": "+1 555"}, "aLeX"), "Alex")

    def test_contacts_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "contacts.json"
            with patch.object(contact_list, "DATA_FILE", path):
                contact_list.save_contacts({"Alex": "+1 555"})
                self.assertEqual(contact_list.load_contacts(), {"Alex": "+1 555"})

    def test_invalid_json_shape_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "contacts.json"
            path.write_text('["Alex"]', encoding="utf-8")
            with patch.object(contact_list, "DATA_FILE", path):
                with self.assertRaises(ValueError):
                    contact_list.load_contacts()

    def test_cli_adds_searches_edits_and_deletes_contact(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "contacts.json"
            answers = [
                "1", "Alex", "+1 555",
                "3", "alex",
                "5", "Alex", "Alex B", "",
                "4", "alex b",
                "6",
            ]
            output = StringIO()
            with patch.object(contact_list, "DATA_FILE", path), \
                    patch("builtins.input", side_effect=answers), \
                    patch("sys.stdout", output):
                contact_list.main()
            self.assertIn("Alex: +1 555", output.getvalue())
            self.assertIn("Contact updated.", output.getvalue())
            self.assertEqual(contact_list.load_contacts(), {})


if __name__ == "__main__":
    unittest.main()
