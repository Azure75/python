def print_board(board):
    print(f"{board['1']} | {board['2']} | {board['3']}")
    print("--+---+--")
    print(f"{board['4']} | {board['5']} | {board['6']}")
    print("--+---+--")
    print(f"{board['7']} | {board['8']} | {board['9']}")

def check_winner(board, mark):
    wins = [('1', '2', '3'), ('4', '5', '6'), ('7', '8', '9'),
            ('1', '4', '7'), ('2', '5', '8'), ('3', '6', '9'),
            ('1', '5', '9'), ('3', '5', '7')]
    return any(board[a] == board[b] == board[c] == mark for a, b, c in wins)

def main():
    board = {str(i): str(i) for i in range(1, 10)}
    turn = 'X'
    for _ in range(9):
        print_board(board)
        move = input(f"Player {turn}, enter your move (1-9): ")
        if move not in board:
            print("Invalid move, enter a number between 1 and 9.")
            continue
        if board[move] not in ['X', 'O']:
            board[move] = turn
        else:
            print("That spot is taken, try again!")
            continue
        if check_winner(board, turn):
            print_board(board)
            print(f"Player {turn} wins!")
            return
        turn = 'O' if turn == 'X' else 'X'
    print("It's a tie!")

if __name__ == "__main__":
    main()