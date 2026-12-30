import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("groceries.json")


def load_items():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open(encoding="utf-8") as file:
        items = json.load(file)
    if not isinstance(items, list) or not all(isinstance(item, str) for item in items):
        raise ValueError(f"{DATA_FILE.name} must contain a JSON list of item names.")
    return items


def save_items(items):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(items, file, indent=2, ensure_ascii=False)


def main():
    try:
        grocery_list = load_items()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load the grocery list: {error}")
        return

    while True:
        action = input("\nOptions: add / remove / show / exit\n> ").strip().lower()
        if action == "add":
            item = input("Item to add: ").strip()
            if not item:
                print("Item name cannot be empty.")
            elif any(existing.casefold() == item.casefold() for existing in grocery_list):
                print("That item is already on the list.")
            else:
                grocery_list.append(item)
                try:
                    save_items(grocery_list)
                except OSError as error:
                    grocery_list.pop()
                    print(f"Could not save the list: {error}")
                else:
                    print(f"Added {item}.")
        elif action == "remove":
            item = input("Item to remove: ").strip()
            match = next((existing for existing in grocery_list
                          if existing.casefold() == item.casefold()), None)
            if match is None:
                print("Item not found.")
            else:
                index = grocery_list.index(match)
                grocery_list.remove(match)
                try:
                    save_items(grocery_list)
                except OSError as error:
                    grocery_list.insert(index, match)
                    print(f"Could not save the list: {error}")
                else:
                    print(f"Removed {match}.")
        elif action == "show":
            if grocery_list:
                print("\n".join(f"- {item}" for item in grocery_list))
            else:
                print("Your list is empty.")
        elif action == "exit":
            print("Goodbye!")
            return
        else:
            print("Choose add, remove, show, or exit.")


if __name__ == "__main__":
    main()
