import os

# Function for clearing the console to make things cleaner to see
def clear_console():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

# Function for displaying the Tic-Tac-Toe board in the console
def display_board(game_board):
    print("----------")
    for row in game_board:
        print('|', end="")
        for cell in row:
            print(f"{cell} |", end="")
        print("\n----------")

# Function for finding the indexes (row and column) on the Tic-Tac-Toe board that a user picked
def index_helper(position):

    if position in range(1,4):
        row = 0
        col = position - 1
    elif position in range(4,7):
        row = 1
        col = position - 4
    else:
        row = 2
        col = position - 7

    return row, col

# Function for asking a user where they want to place their X or O on the game board
def ask_input(board, char):
    choice = 'Wrong'
    vacant = False
    accepted_choices = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

    # while loop for finding a valid user input that is an accepted value and the space on the game board is vacant
    while choice not in accepted_choices or vacant != True:

        choice = input(f"Please pick a position (1-9) to replace with your character {char}: ")

        if choice not in accepted_choices:
            print("Sorry, but you did not choose a correct value. It must be a digit in the range of 1-9")
            continue

        # This if statement checks the player chosen space on the game board to make sure players can't override each others moves
        if choice.isdigit() == True:
            row, col = index_helper(int(choice))
            if board[row][col] != 'X' and board[row][col] != 'O':
                vacant = True
            else:
                print("Sorry, that spot is already taken. Try again.")

    # Returns the players choice as an integer instead of a string to be used in the change_board function later
    return int(choice)

# Function for changing the values on the game board to either X or O using the index_helper function
def change_board(board, position, char):
    row, col = index_helper(position)

    board[row][col] = char
    
    return board

# Function for checking if there is a winner of the game returning true if there is and false if there isn't
def check_winner(board, char):
    # This for loop checks if there is a winner horizontally in any row
    for row in board:
        if row[0] == char and row[1] == char and row[2] == char:
            return True
    
    # This for loop checks if there is a winner in any column
    for num in range(0,3):
        if board[0][num] == char and board[1][num] == char and board[2][num] == char:
            return True

    # These two if statments check if there is a winner in either diagonal
    if board[0][0] == char and board[1][1] == char and board[2][2] == char:
        return True
    
    if board[2][0] == char and board[1][1] == char and board[0][2] == char:
        return True

    return False

# Function for asking player if they want to play again after winning
def game_on_choice():
    decision = 'Wrong'

    # While loop for making sure the player gives an appropriate response
    while decision not in ['Y', 'N']:

        decision = input("Would you like to play again? Y or N: ").upper()

        if decision not in ['Y', 'N']:
            print("Sorry, you need to choose either Y or N.")
    
    if decision == 'Y':
        return True
    else:
        return False

# Main function that runs the Tic-Tac-Toe game with the other functions
def main():
    game_on = True

    # First while loop that creates a new game board and sets winner variable to false
    while game_on:
        clear_console()
        board = [[' ',' ',' '],[' ',' ',' '], [' ',' ',' ']]
        winner = False
        turns = 0

        # Second while loop that displays the game board, goes back and forth asking the plays to pick spots on the board, and checks for a winner
        while winner != True:

            display_board(board)

            position_x = ask_input(board, 'X')

            board = change_board(board, position_x, 'X')

            winner = check_winner(board, 'X')

            clear_console()

            # If a player wins this if statement will break out of the inner while loop to ask if the players want to play again
            if winner:
                display_board(board)
                print("We have a winner!!")
                break

            # Turns variable keeps track if all nine spaces on the board have been filled and if they have and there is no winner then breaks out of the inner loop
            turns += 1

            if turns == 9:
                display_board(board)
                print("Sorry nobody won the game")
                break

            display_board(board)

            position_o = ask_input(board, 'O')

            board = change_board(board, position_o, 'O')

            winner = check_winner(board, 'O')

            clear_console()

            if winner:
                display_board(board)
                print("We have a winner!!")
                break

            turns += 1

            if turns == 9:
                display_board(board)
                print("Sorry nobody won the game")
                break

        # Asks the players if they want to play again after leaving inner while loop
        game_on = game_on_choice()

# Function call to start the game
main()