import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("contacts.json")


def load_contacts():
    if not DATA_FILE.exists():
        return {}
    with DATA_FILE.open(encoding="utf-8") as file:
        contacts = json.load(file)
    if not isinstance(contacts, dict) or not all(
        isinstance(name, str) and isinstance(phone, str)
        for name, phone in contacts.items()
    ):
        raise ValueError(f"{DATA_FILE.name} must contain a JSON object of contacts.")
    return contacts


def save_contacts(contacts):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2, ensure_ascii=False)


def save_change(contacts, previous):
    try:
        save_contacts(contacts)
    except OSError as error:
        contacts.clear()
        contacts.update(previous)
        print(f"Could not save contact changes: {error}")
        return False
    return True


def find_name(contacts, search):
    return next((name for name in contacts if name.casefold() == search.casefold()), None)


def main():
    try:
        contacts = load_contacts()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load contacts: {error}")
        return

    while True:
        print("\n1. Add contact\n2. View all\n3. Search\n4. Delete\n5. Edit\n6. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if not name or not phone:
                print("Name and phone cannot be empty.")
            elif find_name(contacts, name) is not None:
                print("A contact with that name already exists.")
            else:
                previous = contacts.copy()
                contacts[name] = phone
                if save_change(contacts, previous):
                    print("Contact saved.")
        elif choice == "2":
            if contacts:
                for name, phone in sorted(contacts.items(), key=lambda entry: entry[0].casefold()):
                    print(f"{name}: {phone}")
            else:
                print("No contacts saved yet.")
        elif choice == "3":
            name = find_name(contacts, input("Name to search: ").strip())
            print(f"{name}: {contacts[name]}" if name else "Contact not found.")
        elif choice == "4":
            name = find_name(contacts, input("Name to delete: ").strip())
            if name is None:
                print("Contact not found.")
            else:
                previous = contacts.copy()
                del contacts[name]
                if save_change(contacts, previous):
                    print("Contact deleted.")
        elif choice == "5":
            name = find_name(contacts, input("Name to edit: ").strip())
            if name is None:
                print("Contact not found.")
                continue
            new_name = input(f"New name [{name}]: ").strip() or name
            new_phone = input(f"New phone [{contacts[name]}]: ").strip() or contacts[name]
            existing_name = find_name(contacts, new_name)
            if existing_name is not None and existing_name != name:
                print("A contact with that name already exists.")
                continue
            previous = contacts.copy()
            del contacts[name]
            contacts[new_name] = new_phone
            if save_change(contacts, previous):
                print("Contact updated.")
        elif choice == "6":
            print("Goodbye!")
            return
        else:
            print("Choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
