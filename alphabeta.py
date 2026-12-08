'''Step 1: Initialize the Game
1. Create a 3×3 Tic-Tac-Toe board.
2. Initialize all nine positions with empty spaces.
3. Assign X to the human player.
4. Assign O to the computer player.
Step 2: Display the Board
1. Divide the board into three rows and three columns.
2. Display the current board.
3. Display position numbers from 1 to 9 for user reference.
Step 3: Check Winner
1. Define all eight winning combinations (three rows, three columns, and two diagonals).
2. Check whether all three positions in any combination contain the same player's symbol.
3. If yes, return True; otherwise, return False.
Step 4: Check Draw
1. Check whether all positions of the board are occupied.
2. If no empty position exists, declare a draw.
3. Otherwise, continue the game.
Step 5: Take Human Move
1. Ask the human player to enter a position between 1 and 9.
2. Check whether the entered position is valid.
3. Check whether the selected position is empty.
4. If valid, place X in that position.
5. Otherwise, display an error message and ask again.
6. Display the updated board.
Step 6: Check Human Result
1. Check whether the human player has won.
2. If yes, display HUMAN WINS and stop the game.
3. Check whether the board is full.
4. If yes, display GAME DRAW and stop the game.
Step 7: Computer Move Using Minimax
1. Initialize the best score to negative infinity.
2. Check all available empty positions.
3. Place O temporarily in an empty position.
4. Call the Minimax algorithm to calculate the score.
5. Restore the position to empty after evaluating it.
6. Select the position having the highest score.
7. Place O in the best position.
Step 8: Apply Minimax Algorithm with Alpha-Beta Pruning
1. Check the game-winning conditions:
   - If computer wins, return +1.
   - If human wins, return -1.
   - If draw, return 0.
2. If it is the maximizing player's turn (computer):
   - Initialize best score to negative infinity.
   - Try all available positions by placing O.
   - Recursively call Minimax for the minimizing player.
   - Update the best score and alpha value.
3. If it is the minimizing player's turn (human):
   - Initialize best score to positive infinity.
   - Try all available positions by placing X.
   - Recursively call Minimax for the maximizing player.
   - Update the best score and beta value.
4. If beta <= alpha, stop exploring the remaining branches.
5. Return the best score.
Step 9: Check Computer Result
1. Display the updated board after the computer's move.
2. Check whether the computer has won.
3. If yes, display COMPUTER WINS and stop.
4. Check whether the board is full.
5. If yes, display GAME DRAW and stop.
Step 10: Repeat the Game
1. Repeat human and computer moves.
2. Continue until a player wins or the game ends in a draw.
Step 11: Display Final Result
1. If human wins, display HUMAN WIN.
2. If computer wins, display COMPUTER WIN.
3. Otherwise, display DRAW.
4. Stop the program.'''
board = [" " for i in range(9)]
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + board[i] + " | " + board[i+1] + " | " + board[i+2])
        if i < 6:
            print("---|---|---")
    print()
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
    for position in win_positions:
        if (board[position[0]] == player and
            board[position[1]] == player and
            board[position[2]] == player):
            return True
    return False
def is_draw():
    return " " not in board
def minimax(alpha, beta, is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_draw():
        return 0
    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(alpha, beta, False)
                board[i] = " "
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(alpha, beta, True)
                board[i] = " "
                best_score = min(best_score, score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score
def computer_move():
    best_score = -float("inf")
    best_move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(-float("inf"), float("inf"), False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    board[best_move] = "O"
    print("Computer chooses position:", best_move + 1)
def human_move():
    while True:
        move = int(input("Enter your position (1-9): "))
        if move < 1 or move > 9:
            print("Invalid position! Enter between 1 and 9.")
        elif board[move - 1] != " ":
            print("Position already occupied! Try again.")
        else:
            board[move - 1] = "X"
            break
print("===== TIC TAC TOE GAME =====")
print("Human = X")
print("Computer = O")
print("\nPosition Numbers:")
print(" 1 | 2 | 3")
print("---|---|---")
print(" 4 | 5 | 6")
print("---|---|---")
print(" 7 | 8 | 9")
display_board()
while True:
    human_move()
    print("\nBoard after Human Move:")
    display_board()
    if check_winner("X"):
        print("Congratulations! HUMAN WINS!")
        break
    if is_draw():
        print("GAME DRAW!")
        break
    computer_move()
    print("\nBoard after Computer Move:")
    display_board()
    if check_winner("O"):
        print("COMPUTER WINS!")
        break
    if is_draw():
        print("GAME DRAW!")
        break
print("\n===== FINAL RESULT =====")
if check_winner("X"):
    print("Result: HUMAN WIN")
elif check_winner("O"):
    print("Result: COMPUTER WIN")
else:
    print("Result: DRAW")