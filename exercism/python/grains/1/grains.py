def square(number):
    multiplier_no = 2
    square_1 = 1
    if number == 1:
        return square_1
    if 1<number<=64:
        for i in range(number-1):
            square_1 = square_1*multiplier_no
    else:
        raise ValueError("square must be between 1 and 64")
    return square_1

def total():
    list_squares = []
    total = 0
    for i in range(1,64+1):
        num_squares = square(i)
        list_squares.append(num_squares)
    for num_sq in list_squares:
        total += num_sq
    return total