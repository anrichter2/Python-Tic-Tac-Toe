import os

def display_board(game_board):
    print("----------")
    for row in game_board:
        print('|', end="")
        for cell in row:
            print(f"{cell} |", end="")
        print("\n----------")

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

def ask_input(board, char):
    choice = 'Wrong'
    vacant = False
    accepted_choices = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

    while choice not in accepted_choices or vacant != True:

        choice = input(f"Please pick a position (1-9) to replace with your character {char}: ")

        if choice not in accepted_choices:
            print("Sorry, but you did not choose a correct value. It must be a digit in the range of 1-9")
            continue

        # Might get rid of first if statment because might not be needed
        if choice.isdigit() == True:
            row, col = index_helper(int(choice))
            print(f"{board[row][col]}")
            if board[row][col] != 'X' and board[row][col] != 'O':
                vacant = True
            else:
                print("Sorry, that spot is already taken. Try again.")

    return int(choice)

def change_board(board, position, char):
    row, col = index_helper(position)

    board[row][col] = char
    
    return board

def check_winner(board, char):
    for row in board:
        if row[0] == char and row[1] == char and row[2] == char:
            return True
    
    for num in range(0,3):
        if board[0][num] == char and board[1][num] == char and board[2][num] == char:
            return True

    if board[0][0] == char and board[1][1] == char and board[2][2] == char:
        return True
    
    if board[2][0] == char and board[1][1] == char and board[0][2] == char:
        return True

    return False

def game_on_choice():
    decision = 'Wrong'

    while decision not in ['Y', 'N']:

        decision = input("Would you like to play again? Y or N: ")

        if decision not in ['Y', 'N']:
            print("Sorry, you need to choose wither Y or N.")
    
    if decision == 'Y':
        return True

    else:
        return False

# What I need to get this to work
# Display board at beginning
# Ask for input from X
# Check for winner
# update and display board
# Ask for input from O
# Check for winner
# After a winner ask to play again

def main():
    game_on = True


    while game_on:
        board = [[' ',' ',' '],[' ',' ',' '], [' ',' ',' ']]
        winner = False

        while winner != True:

            display_board(board)

            position_x = ask_input(board, 'X')

            board = change_board(board, position_x, 'X')

            winner = check_winner(board, 'X')

            if winner:
                display_board(board)
                print("We have a Winner")
                break

            display_board(board)

            position_o = ask_input(board, 'O')

            board = change_board(board, position_o, 'O')

            winner = check_winner(board, 'O')

            if winner:
                display_board(board)
                print("We have a Winner")
                break

        game_on = game_on_choice()

main()