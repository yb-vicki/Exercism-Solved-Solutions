# Contact List

A command-line contact book with add, list, search, edit, and delete features. Contacts are saved to `contacts.json` beside the script and loaded the next time the app runs. Names are matched without regard to capitalization; phone numbers are kept as text so formatting such as `+` is preserved.

## Run

```powershell
python "contact_list.py"
```

Requires Python 3. The app uses only the Python standard library. Run tests with `python -m unittest`.
