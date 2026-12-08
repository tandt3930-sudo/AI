
# TIC-TAC-TOE USING MINIMAX ALGORITHM

# ALGORITHM:
# 1. Create an empty 3x3 board.
# 2. Assign X to the human and O to the computer.
# 3. Display the board.
# 4. Accept the human player's move.
# 5. Check whether the position is empty.
# 6. Place X in the selected position.
# 7. Check for a winner or draw.
# 8. If the game is not over, call Minimax.
# 9. In Minimax:
#       a. If computer wins, return +1.
#       b. If human wins, return -1.
#       c. If draw, return 0.
#       d. MAX selects the maximum score.
#       e. MIN selects the minimum score.
# 10. Computer selects the best possible move.
# 11. Place O on the board.
# 12. Repeat until the game ends.
# 13. Display the result.
# 14. Stop.

board = [" " for i in range(9)]

human = "X"
computer = "O"


# Function to display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--|---|--")
    print()


# Function to check winner
def check_winner(player):
    win_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for pos in win_positions:
        if (board[pos[0]] == player and
            board[pos[1]] == player and
            board[pos[2]] == player):
            return True

    return False


# Function to check draw
def is_draw():
    return " " not in board


# Minimax algorithm
def minimax(is_maximizing):

    if check_winner(computer):
        return 1

    if check_winner(human):
        return -1

    if is_draw():
        return 0

    if is_maximizing:

        best_score = -100

        for i in range(9):
            if board[i] == " ":
                board[i] = computer

                score = minimax(False)

                board[i] = " "

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = 100

        for i in range(9):
            if board[i] == " ":
                board[i] = human

                score = minimax(True)

                board[i] = " "

                best_score = min(best_score, score)

        return best_score


# Function for computer move
def computer_move():

    best_score = -100
    best_move = -1

    for i in range(9):
        if board[i] == " ":

            board[i] = computer

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = computer

    print("Computer selected position:", best_move + 1)


# Main program
print("===== TIC TAC TOE GAME =====")

print("Human: X")
print("Computer: O")

print("Positions:")
print("1 | 2 | 3")
print("--|---|--")
print("4 | 5 | 6")
print("--|---|--")
print("7 | 8 | 9")

while True:

    display_board()

    # Human move
    move = int(input("Enter your position (1-9): "))

    if move < 1 or move > 9 or board[move - 1] != " ":
        print("Invalid move! Try again.")
        continue

    board[move - 1] = human

    if check_winner(human):
        display_board()
        print("Human Wins!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break

    # Computer move
    computer_move()

    if check_winner(computer):
        display_board()
        print("Computer Wins!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break
