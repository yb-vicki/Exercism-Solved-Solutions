import string

def is_valid(isbn):
    isbn = isbn.replace("-", "")  # remove all hyphens
    if len(isbn) != 10:
        return False

    counter = 0
    for index, char in enumerate(isbn):
        if char == "X":
            if index != 9:  # 'X' only allowed as last character
                return False
            value = 10
        elif char.isdigit():
            value = int(char)
        else:
            return False  # invalid character
        counter += value * (10 - index)

    return counter % 11 == 0
