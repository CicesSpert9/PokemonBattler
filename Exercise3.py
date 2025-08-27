from copy import deepcopy

original_board = [
    ["0", "0", "0"],
    ["0", "R", "0"],
    ["0", "0", "0"]
]

# Create a deep copy of the board
copied_board = deepcopy(original_board)

# Simulate a new move (changing the position of "R")
copied_board[0][1]= "b"  # Reset previous position

# Print both boards to compare
print("Original Board:")
for row in original_board:
    print(row)

print("Copied Board with Simulated Move:")
for row in copied_board:
    print(row)