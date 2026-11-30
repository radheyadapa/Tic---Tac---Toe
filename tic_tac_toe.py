import random


# Creating the board
board = [" "] * 9


# Function to display the board
def display_board():

    cells = []

    for i in range(9):
        if board[i] == " ":
            cells.append(str(i + 1))
        else:
            cells.append(board[i])

    print()
    print(" " + cells[0] + " | " + cells[1] + " | " + cells[2])
    print("___|___|___")
    print(" " + cells[3] + " | " + cells[4] + " | " + cells[5])
    print("___|___|___")
    print(" " + cells[6] + " | " + cells[7] + " | " + cells[8])
    print()


# Function to check whether someone has won
def check_winner():

    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:

        a = combination[0]
        b = combination[1]
        c = combination[2]

        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


# Function for the player's move
def player_move():

    while True:

        position = input("Enter a position (1-9): ")

        if not position.isdigit():
            print("Please enter a valid number!")
            continue

        position = int(position)

        if position < 1 or position > 9:
            print("Choose a number between 1 and 9!")
            continue

        if board[position - 1] != " ":
            print("That position is already occupied!")
            continue

        board[position - 1] = "X"

        break


# Function for the computer's move
def computer_move():

    empty_positions = []

    for i in range(9):
        if board[i] == " ":
            empty_positions.append(i)

    position = random.choice(empty_positions)

    board[position] = "O"

    print("Computer chose position:", position + 1)


# Main game function
def play_game():

    print("WELCOME TO TIC-TAC-TOE!")

    while True:

        display_board()

        # Player's turn
        player_move()

        winner = check_winner()

        if winner == "X":
            display_board()
            print("Congratulations! You won!")
            break

        if " " not in board:
            display_board()
            print("It's a draw!")
            break

        # Computer's turn
        computer_move()

        winner = check_winner()

        if winner == "O":
            display_board()
            print("Computer wins! Better luck next time!")
            break

        if " " not in board:
            display_board()
            print("It's a draw!")
            break


# Starting the game
play_game()