import json
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


DATA_FILE = Path(__file__).with_name("expenses.json")


def parse_amount(raw):
    try:
        amount = Decimal(raw.strip())
    except InvalidOperation:
        raise ValueError("Enter a valid amount, such as 12.50.")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    try:
        return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValueError("Amount is too large to track.")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open(encoding="utf-8") as file:
        expenses = json.load(file)
    if not isinstance(expenses, list) or not all(
        isinstance(entry, dict)
        and isinstance(entry.get("amount"), str)
        and isinstance(entry.get("category"), str)
        and isinstance(entry.get("date"), str)
        for entry in expenses
    ):
        raise ValueError(f"{DATA_FILE.name} contains invalid expense data.")
    try:
        for entry in expenses:
            amount = Decimal(entry["amount"])
            if not amount.is_finite() or amount <= 0:
                raise ValueError
    except (InvalidOperation, ValueError):
        raise ValueError(f"{DATA_FILE.name} contains an invalid expense amount.")
    return expenses


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2, ensure_ascii=False)


def main():
    try:
        expenses = load_expenses()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load expenses: {error}")
        return

    while True:
        print("\nPersonal Finance Tracker\n1. Add expense\n2. View expenses"
              "\n3. Total spending\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                amount = parse_amount(input("Amount ($): "))
            except ValueError as error:
                print(error)
                continue
            category = input("Category: ").strip()
            if not category:
                print("Category cannot be empty.")
                continue
            expenses.append({
                "amount": str(amount),
                "category": category,
                "date": date.today().isoformat(),
            })
            try:
                save_expenses(expenses)
            except OSError as error:
                expenses.pop()
                print(f"Could not save the expense: {error}")
                continue
            print("Expense saved.")
        elif choice == "2":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for entry in expenses:
                    print(f"{entry['date']}  ${Decimal(entry['amount']):.2f}"
                          f"  {entry['category']}")
        elif choice == "3":
            total = sum((Decimal(entry["amount"]) for entry in expenses), Decimal("0"))
            print(f"Total spending: ${total:.2f}")
        elif choice == "4":
            print("Goodbye!")
            return
        else:
            print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
