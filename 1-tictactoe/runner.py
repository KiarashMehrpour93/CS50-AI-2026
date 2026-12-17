"""Console runner: play against the optimal Minimax player."""
import tictactoe as game

def show(board):
    print("\n  0   1   2")
    for i, row in enumerate(board):
        print(f"{i} " + " | ".join(cell or " " for cell in row))
        if i < 2: print("  ---+---+---")

def main():
    board = game.initial_state()
    print("You are X; computer is O.")
    while not game.terminal(board):
        show(board)
        if game.player(board) == game.X:
            try:
                r, c = map(int, input("Row and column (0-2): ").split())
                board = game.result(board, (r, c))
            except (ValueError, TypeError):
                print("Invalid move. Enter two coordinates for an empty cell.")
        else:
            move = game.minimax(board)
            print(f"Computer plays {move[0]} {move[1]}")
            board = game.result(board, move)
    show(board)
    print("Winner:", game.winner(board) or "Draw")

if __name__ == "__main__":
    main()
