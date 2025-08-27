



board = [
    ["0", "0", "0"],
    ["0", "0", "0"],
    ["0", "0", "0"]
]

# Print the center cell
print("Center cell is:"board[1][1])

# Change the middle spot of the bottom row to "R"
board[2][1] = "R"

# Print the board again, one row at a time
for row in board:
    print(row)
