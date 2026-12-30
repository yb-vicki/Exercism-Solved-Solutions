WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def winner(board):
    for first, second, third in WINNING_LINES:
        if board[first] != " " and board[first] == board[second] == board[third]:
            return board[first]
    return None


def display_board(board):
    cells = [value if value != " " else str(index + 1)
             for index, value in enumerate(board)]
    print(f"\n {cells[0]} | {cells[1]} | {cells[2]}")
    print("---+---+---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]}")
    print("---+---+---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]}\n")


def play_game():
    board = [" "] * 9
    current_player = "X"

    while True:
        display_board(board)
        try:
            position = int(input(f"Player {current_player}, choose a square (1-9): "))
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        if not 1 <= position <= 9:
            print("Choose a square from 1 to 9.")
            continue
        if board[position - 1] != " ":
            print("That square is already taken.")
            continue

        board[position - 1] = current_player
        if winner(board):
            display_board(board)
            print(f"Player {current_player} wins!")
            return
        if " " not in board:
            display_board(board)
            print("It's a draw!")
            return
        current_player = "O" if current_player == "X" else "X"


def main():
    print("Tic-Tac-Toe")
    while True:
        play_game()
        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            return


if __name__ == "__main__":
    main()
