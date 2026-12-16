"""Tic-Tac-Toe with optimal minimax play."""
X, O, EMPTY = "X", "O", None

def initial_state(): return [[EMPTY, EMPTY, EMPTY] for _ in range(3)]

def player(board):
    return X if sum(cell == X for row in board for cell in row) <= sum(cell == O for row in board for cell in row) else O

def actions(board):
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] is EMPTY}

def result(board, action):
    if action not in actions(board): raise ValueError("Invalid action")
    new = [row[:] for row in board]
    new[action[0]][action[1]] = player(board)
    return new

def winner(board):
    lines = board + [[board[i][j] for i in range(3)] for j in range(3)]
    lines += [[board[i][i] for i in range(3)], [board[i][2-i] for i in range(3)]]
    for line in lines:
        if line[0] is not EMPTY and line.count(line[0]) == 3: return line[0]
    return None

def terminal(board): return winner(board) is not None or not actions(board)

def utility(board):
    w = winner(board)
    return 1 if w == X else -1 if w == O else 0

def minimax(board):
    if terminal(board): return None
    turn = player(board)
    best_action, best_value = None, (-2 if turn == X else 2)
    for action in sorted(actions(board)):
        value = _min_value(result(board, action)) if turn == X else _max_value(result(board, action))
        if (turn == X and value > best_value) or (turn == O and value < best_value):
            best_action, best_value = action, value
    return best_action

def _max_value(board):
    if terminal(board): return utility(board)
    return max(_min_value(result(board, a)) for a in actions(board))

def _min_value(board):
    if terminal(board): return utility(board)
    return min(_max_value(result(board, a)) for a in actions(board))

if __name__ == "__main__":
    b = initial_state()
    while not terminal(b):
        print("\n".join(" | ".join(c or " " for c in r) for r in b))
        if player(b) == X:
            try: move = tuple(map(int, input("Move row,col (0-2): ").split(",")))
            except Exception: continue
        else: move = minimax(b)
        try: b = result(b, move)
        except ValueError: print("Invalid move")
    print("Winner:", winner(b) or "Draw")
