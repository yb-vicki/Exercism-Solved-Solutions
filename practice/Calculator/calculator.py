from decimal import Decimal, InvalidOperation


def calculate(first, operator, second):
    if not first.is_finite() or not second.is_finite():
        raise ValueError("Enter finite numbers.")
    operations = {
        "+": lambda: first + second,
        "-": lambda: first - second,
        "*": lambda: first * second,
        "/": lambda: first / second,
    }
    if operator not in operations:
        raise ValueError("Choose +, -, *, or /.")
    if operator == "/" and second == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return operations[operator]()


def main():
    print("Simple Calculator")
    while True:
        try:
            first = Decimal(input("First number: ").strip())
            operator = input("Operation (+, -, *, /): ").strip()
            second = Decimal(input("Second number: ").strip())
            result = calculate(first, operator, second)
        except InvalidOperation:
            print("Please enter valid numbers.")
        except (ValueError, ZeroDivisionError) as error:
            print(error)
        else:
            print(f"Result: {result}")

        if input("Another calculation? (y/n): ").strip().lower() != "y":
            print("Goodbye!")
            return


if __name__ == "__main__":
    main()
