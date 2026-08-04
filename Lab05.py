# 1. Name:
#      Tess Hollinger
# 2. Assignment Name:
#      Lab 06 : Sudoku Program
# 3. Assignment Description:
#      This program lets the user play Sudoku using a board stored in a JSON file.
#      It checks that moves follow Sudoku rules and saves the board when finished.
# 4. What was the hardest part? Be as specific as possible.
#      The hardest part was probably the play_round function, because there are a lot of different checks that need to be done to make sure the user's move is valid. 
#      I had to make sure to check for all the different ways a move could be invalid, and 
#      it took a while to get all the logic right.
# 5. How long did it take for you to complete the assignment?
#      3 hours

import json


# Reads the Sudoku board from a JSON file.
def read_board(file_name):
    with open(file_name, "r") as board_file:
        sudoku_data = json.load(board_file)

    return sudoku_data["board"]


# Saves the Sudoku board to a JSON file.
def write_board(file_name, sudoku_board):
    sudoku_data = {"board": sudoku_board}

    with open(file_name, "w") as board_file:
        json.dump(sudoku_data, board_file)


# Displays the Sudoku board in a formatted grid.
def display_board(sudoku_board):
    print("    A B C D E F G H I")

    for row in range(9):
        if row == 3 or row == 6:
            print("   -----+-----+-----")

        print(row + 1, end="  ")

        for col in range(9):
            value = sudoku_board[row][col]

            if value == 0:
                print(" ", end="")
            else:
                print(value, end="")

            if col == 2 or col == 5:
                print("|", end="")
            else:
                print(" ", end="")

        print()


# Checks if the users coordinate input is validd
def is_input_legal(user_coordinate):
    user_coordinate = user_coordinate.upper()

    if len(user_coordinate) != 2:
        return False

    first = user_coordinate[0]
    second = user_coordinate[1]

    # I found out i can do the 'not in', and this saved me
    # from doing a long if statement with 9 or 10 elif statements
    if first in "ABCDEFGHI" and second in "123456789":
        return True

    if first in "123456789" and second in "ABCDEFGHI":
        return True

    return False


# turns the coord. into row and column 
def parse_input(user_coordinate):
    user_coordinate = user_coordinate.upper()

    if user_coordinate[0] in "ABCDEFGHI":
        column_number = ord(user_coordinate[0]) - ord("A")
        row_number = int(user_coordinate[1]) - 1
    else:
        row_number = int(user_coordinate[0]) - 1
        column_number = ord(user_coordinate[1]) - ord("A")

    return row_number, column_number


# Checks if a number is between 1 - 9.
def is_number_valid(new_number):
    return 1 <= new_number <= 9


# Checks if a number already exists in the selected row.
def number_in_row(sudoku_board, row_number, new_number):
    return new_number in sudoku_board[row_number]


# Checks if a number already exists in the selected column.
def number_in_column(sudoku_board, column_number, new_number):
    for row in range(9):
        if sudoku_board[row][column_number] == new_number:
            return True

    return False


# Checks if a number already exists in the selected 3x3 square.
def number_in_square(sudoku_board, row_number, column_number, new_number):
    start_row = (row_number // 3) * 3
    start_col = (column_number // 3) * 3

    for row in range(start_row, start_row + 3):
        for col in range(start_col, start_col + 3):
            if sudoku_board[row][col] == new_number:
                return True

    return False


# the math of the game
def play_round(sudoku_board):
    user_coordinate = input("Pick a spot or press Q to quit:\n> ")

    if user_coordinate.upper() == "Q":
        return False

    if not is_input_legal(user_coordinate):
        print("That spot is not valid.")
        return True

    # I found out what parse_input is for, and this saved me
    # from doing the same code twice in the play_round function
    row_number, column_number = parse_input(user_coordinate)

    if sudoku_board[row_number][column_number] != 0:
        print("That spot is already filled.")
        return True

    new_number_text = input(f"What number goes in {user_coordinate.upper()}? ")

    if not new_number_text.isdigit():
        print("That number is not valid.")
        return True

    new_number = int(new_number_text)

    if not is_number_valid(new_number):
        print("That number is not valid.")
        return True

    if number_in_row(sudoku_board, row_number, new_number):
        print("That number is already in that row.")
        return True

    if number_in_column(sudoku_board, column_number, new_number):
        print("That number is already in that column.")
        return True

    if number_in_square(sudoku_board, row_number, column_number, new_number):
        print("That number is already in that square.")
        return True

    sudoku_board[row_number][column_number] = new_number

    return True


def main():
    file_name = input("What Sudoku file do you want to open? ")

    try:
        sudoku_board = read_board(file_name)
    except FileNotFoundError:
        print("I couldn't find that file.")
        return

    still_playing = True

    while still_playing:
        display_board(sudoku_board)
        still_playing = play_round(sudoku_board)

    write_board(file_name, sudoku_board)
    print("Board saved!")


main()