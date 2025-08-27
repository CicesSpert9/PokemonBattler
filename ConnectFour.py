import random
from copy import deepcopy

HEIGHT = 6
WIDTH = 7

def initialize():
    return [['0'] * WIDTH for _ in range(HEIGHT)]

def print_board(board):
    print("1 2 3 4 5 6 7")
    print("_" * 13)
    for row in board:
        print("|".join(row))

def get_move(board, player):
    while True:
        try:
            col = int(input(f"Player {player}, enter a column (1-{WIDTH}): "))
            if 1 <= col <= WIDTH:
                col -= 1
                for i in range(HEIGHT):
                    if board[i][col] == "0":
                        return col
                print("That column is full. Try another.")
            else:
                print("Invalid input. Column must be between 1 and 7.")
        except ValueError:
            print("Please enter a valid number.")

def get_comp_move(board, comp, user):
    for col in range(WIDTH):
        temp_board = deepcopy(board)
        if is_valid_move(temp_board, col):
            make_move(temp_board, comp, col)
            if check_win(temp_board) == comp:
                return col

    for col in range(WIDTH):
        temp_board = deepcopy(board)
        if is_valid_move(temp_board, col):
            make_move(temp_board, user, col)
            if check_win(temp_board) == user:
                return col

    valid_cols = [col for col in range(WIDTH) if is_valid_move(board, col)]
    return random.choice(valid_cols)

def is_valid_move(board, col):
    return board[0][col] == "0"

def make_move(board, player, col):
    for i in range(HEIGHT - 1, -1, -1):
        if board[i][col] == "0":
            board[i][col] = player
            break
    return board

def check_win(board):
    # Horizontal
    for row in range(HEIGHT):
        for col in range(WIDTH - 3):
            if board[row][col] != "0" and all(board[row][col + i] == board[row][col] for i in range(4)):
                return board[row][col]

    # Vertical
    for col in range(WIDTH):
        for row in range(HEIGHT - 3):
            if board[row][col] != "0" and all(board[row + i][col] == board[row][col] for i in range(4)):
                return board[row][col]

    # Diagonal /
    for row in range(3, HEIGHT):
        for col in range(WIDTH - 3):
            if board[row][col] != "0" and all(board[row - i][col + i] == board[row][col] for i in range(4)):
                return board[row][col]

    # Diagonal \
    for row in range(HEIGHT - 3):
        for col in range(WIDTH - 3):
            if board[row][col] != "0" and all(board[row + i][col + i] == board[row][col] for i in range(4)):
                return board[row][col]

    # Check tie
    if all(board[0][col] != "0" for col in range(WIDTH)):
        return "Tie"

    return ""

def main():
    board = initialize()
    player = "R"
    winner = ""

    while winner == "":
        print_board(board)
        if player == "R":
            print("User's turn")
            col = get_move(board, player)
        else:
            print("Computer's turn")
            col = get_comp_move(board, "B", "R")
        board = make_move(board, player, col)
        winner = check_win(board)
        player = "B" if player == "R" else "R"

    print_board(board)
    if winner == "Tie":
        print("It's a tie!")
    else:
        print(f"Player {winner} wins!")

if __name__ == "__main__":
    main()