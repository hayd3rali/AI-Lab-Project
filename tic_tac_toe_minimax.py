import math

board = [' ' for _ in range(9)]

PLAYER = 'X'   
AI = 'O'      


def print_board():
   
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def available_moves():
    
    moves = []
    for i in range(9):
        if board[i] == ' ':
            moves.append(i)
    return moves


def check_winner(brd, player):
   
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   
        [0, 4, 8], [2, 4, 6]               
    ]

    for combo in winning_combinations:
        if brd[combo[0]] == brd[combo[1]] == brd[combo[2]] == player:
            return True
    return False


def is_board_full(brd):
    return ' ' not in brd


def minimax(brd, depth, is_maximizing):

    # Base cases: check if the game has ended
    if check_winner(brd, AI):
        return 10 - depth
    if check_winner(brd, PLAYER):
        return depth - 10
    if is_board_full(brd):
        return 0

    if is_maximizing:
        
        best_score = -math.inf
        for move in available_moves_for(brd):
            brd[move] = AI
            score = minimax(brd, depth + 1, False)
            brd[move] = ' '   
            best_score = max(best_score, score)
        return best_score

    else:
    
        best_score = math.inf
        for move in available_moves_for(brd):
            brd[move] = PLAYER
            score = minimax(brd, depth + 1, True)
            brd[move] = ' '   
            best_score = min(best_score, score)
        return best_score


def available_moves_for(brd):
    return [i for i in range(9) if brd[i] == ' ']


def best_move():
    
    best_score = -math.inf
    move = -1

    for i in available_moves():
        board[i] = AI
        score = minimax(board, 0, False)
        board[i] = ' '   # undo the move after testing

        if score > best_score:
            best_score = score
            move = i

    return move

def reset_board():
    for i in range(9):
        board[i] = ' '


def play_game():

    print("=======================================")
    print("   TIC-TAC-TOE  (You are 'X', AI is 'O')")
    print("=======================================")
    print("Board positions are numbered 0 to 8 like this:")
    print(" 0 | 1 | 2 ")
    print(" 3 | 4 | 5 ")
    print(" 6 | 7 | 8 ")

    print_board()

    while True:
        
        try:
            move = int(input("Enter your move (0-8): "))
        except ValueError:
            print("Please enter a number between 0 and 8.")
            continue

        if move not in available_moves():
            print("Invalid move, try again.")
            continue

        board[move] = PLAYER
        print_board()

        if check_winner(board, PLAYER):
            print("Congratulations! You win!")
            break

        if is_board_full(board):
            print("It's a draw!")
            break


        print("AI is thinking...")
        ai_move = best_move()
        board[ai_move] = AI
        print(f"AI chose position {ai_move}")
        print_board()

        if check_winner(board, AI):
            print("AI wins! Better luck next time.")
            break

        if is_board_full(board):
            print("It's a draw!")
            break



if __name__ == "__main__":
    while True:
        play_game()

        again = input("Play again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break
        reset_board()
