"""Tic-Tac-Toe game logic and an optimal Minimax player."""
X = "X"
O = "O"
EMPTY = None


def _validate_board(board):
    if not isinstance(board, list) or len(board) != 3:
        raise ValueError("Board must have exactly three rows.")
    if any(not isinstance(row, list) or len(row) != 3 for row in board):
        raise ValueError("Each board row must have exactly three cells.")
    if any(cell not in (X, O, EMPTY) for row in board for cell in row):
        raise ValueError("Board cells must be X, O, or None.")


def initial_state():
    return [[EMPTY for _ in range(3)] for _ in range(3)]


def player(board):
    _validate_board(board)
    x_count = sum(cell == X for row in board for cell in row)
    o_count = sum(cell == O for row in board for cell in row)
    return X if x_count == o_count else O


def actions(board):
    _validate_board(board)
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] is EMPTY}


def result(board, action):
    _validate_board(board)
    if terminal(board):
        raise ValueError("Cannot move after the game has ended.")
    if not isinstance(action, tuple) or len(action) != 2:
        raise ValueError("Action must be a (row, column) tuple.")
    if action not in actions(board):
        raise ValueError("Invalid action.")
    i, j = action
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    _validate_board(board)
    lines = list(board)
    lines.extend([[board[i][j] for i in range(3)] for j in range(3)])
    lines.extend([
        [board[i][i] for i in range(3)],
        [board[i][2 - i] for i in range(3)]
    ])
    for line in lines:
        if line[0] is not EMPTY and line.count(line[0]) == 3:
            return line[0]
    return None


def terminal(board):
    return winner(board) is not None or not actions(board)


def utility(board):
    result_winner = winner(board)
    return 1 if result_winner == X else -1 if result_winner == O else 0


def _max_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    value = -2
    for action in sorted(actions(board)):
        value = max(value, _min_value(result(board, action), alpha, beta))
        alpha = max(alpha, value)
        if alpha >= beta:
            break
    return value


def _min_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    value = 2
    for action in sorted(actions(board)):
        value = min(value, _max_value(result(board, action), alpha, beta))
        beta = min(beta, value)
        if alpha >= beta:
            break
    return value


def minimax(board):
    _validate_board(board)
    if terminal(board):
        return None

    turn = player(board)
    best_action = None
    best_value = -2 if turn == X else 2
    for action in sorted(actions(board)):
        next_board = result(board, action)
        value = (
            _min_value(next_board, -2, 2)
            if turn == X else _max_value(next_board, -2, 2)
        )
        if (turn == X and value > best_value) or (turn == O and value < best_value):
            best_action, best_value = action, value
    return best_action


if __name__ == "__main__":
    board = initial_state()
    while not terminal(board):
        print("\n".join(" | ".join(cell or " " for cell in row) for row in board))
        if player(board) == X:
            try:
                move = tuple(map(int, input("Move row,col (0-2): ").split(",")))
                board = result(board, move)
            except (ValueError, TypeError):
                print("Invalid move. Try again.")
        else:
            board = result(board, minimax(board))
    print("Winner:", winner(board) or "Draw")
