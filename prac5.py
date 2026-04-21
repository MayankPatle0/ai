import math
import random

board = [' ' for _ in range(9)]

def print_board():
    for i in range(3):
        print(board[i*3] + " | " + board[i*3+1] + " | " + board[i*3+2])
        print("-"*9)

def choose_difficulty():
    print("Select difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    
    choice = input("Enter choice (1/2/3): ")
    
    if choice == '1':
        return 'easy'
    elif choice == '2':
        return 'medium'
    else:
        return 'hard'

def check_winner(b, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for pos in win_positions:
        if b[pos[0]] == b[pos[1]] == b[pos[2]] == player:
            return True
    return False

def is_draw(b):
    return ' ' not in b

def minimax(b, depth, is_max):
    if check_winner(b, 'O'):
        return 1
    if check_winner(b, 'X'):
        return -1
    if is_draw(b):
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b, depth+1, False)
                b[i] = ' '
                best = max(best, score)
        return best
    else:
        best = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                score = minimax(b, depth+1, True)
                b[i] = ' '
                best = min(best, score)
        return best

def best_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, 0, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    board[move] = 'O'

def random_move():
    available = [i for i in range(9) if board[i] == ' ']
    move = random.choice(available)
    board[move] = 'O'

def ai_move(level):
    if level == 'easy':
        random_move()
    elif level == 'medium':
        
        if random.random() < 0.5:
            random_move()
        else:
            best_move()
    else:  
        best_move()

def play_game():
    level = choose_difficulty()
    
    print("\nPositions are 0-8")
    print_board()

    while True:
        try:
            pos = int(input("Enter your move (0-8): "))
        except:
            print("Invalid input")
            continue

        if pos < 0 or pos > 8 or board[pos] != ' ':
            print("Invalid move")
            continue

        board[pos] = 'X'

        if check_winner(board, 'X'):
            print_board()
            print("You win")
            break

        if is_draw(board):
            print_board()
            print("Draw")
            break

        ai_move(level)

        if check_winner(board, 'O'):
            print_board()
            print("AI wins")
            break

        if is_draw(board):
            print_board()
            print("Draw")
            break

        print_board()

play_game()