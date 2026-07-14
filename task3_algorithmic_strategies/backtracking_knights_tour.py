# Knight's Tour (Backtracking)
#
# Problem: place a knight on square (0,0) of an n x n chessboard, and find
# a sequence of knight moves that visits every square EXACTLY once.
#
# Approach: try a move, recurse to try to complete the rest of the tour
# from there. If we get stuck (no move works), UNDO the last move
# ("backtrack") and try a different one instead.
#
# Without any pruning, this explores up to 8 possible knight moves at
# every square - that's roughly O(8^(n*n)) in the worst case, which is
# only usable for very small boards.
#
# PRUNING STRATEGY - Warnsdorff's Rule:
# Instead of trying moves in a fixed order, at each step we sort the
# possible next moves by how many FURTHER onward moves they have
# available, and try the most "constrained" (fewest onward options)
# square FIRST. Intuition: a square with few remaining options is more
# likely to get stranded later, so we should visit it while we still
# CAN, rather than save it for last when it might already be surrounded
# by visited squares. This does not change what counts as a valid
# solution - it just changes the ORDER we try moves, which drastically
# cuts down how often we need to backtrack.

KNIGHT_MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1),
]


def is_valid_square(x, y, n, board):
    return 0 <= x < n and 0 <= y < n and board[x][y] == -1


def count_onward_moves(x, y, n, board):
    # how many valid moves are available FROM (x, y) - used by Warnsdorff's rule
    count = 0
    for dx, dy in KNIGHT_MOVES:
        if is_valid_square(x + dx, y + dy, n, board):
            count += 1
    return count


def solve_knights_tour(n, use_warnsdorff=True):
    board = [[-1 for _ in range(n)] for _ in range(n)]
    board[0][0] = 0  # start at top-left corner, first square visited = move 0

    stats = {"backtracks": 0, "squares_tried": 0}

    success = _solve(board, 0, 0, 1, n, use_warnsdorff, stats)

    if success:
        return board, stats
    else:
        return None, stats


def _solve(board, x, y, move_count, n, use_warnsdorff, stats):
    if move_count == n * n:
        return True  # every square has been visited - done!

    # collect all valid next moves from (x, y)
    candidates = []
    for dx, dy in KNIGHT_MOVES:
        nx, ny = x + dx, y + dy
        if is_valid_square(nx, ny, n, board):
            candidates.append((nx, ny))

    if use_warnsdorff:
        # try the move with the FEWEST onward options first (the pruning strategy)
        candidates.sort(key=lambda pos: count_onward_moves(pos[0], pos[1], n, board))

    for nx, ny in candidates:
        stats["squares_tried"] += 1
        board[nx][ny] = move_count
        if _solve(board, nx, ny, move_count + 1, n, use_warnsdorff, stats):
            return True
        board[nx][ny] = -1  # undo this move (backtrack) and try the next candidate
        stats["backtracks"] += 1

    return False  # no candidate move worked from here


def print_board(board):
    n = len(board)
    for row in board:
        print(" ".join(f"{cell:3d}" for cell in row))


# Runs only when you execute this file directly:
# python task3_algorithmic_strategies\backtracking_knights_tour.py
if __name__ == "__main__":
    n = 5

    print(f"Solving Knight's Tour on a {n}x{n} board WITHOUT pruning (plain order)...")
    board_plain, stats_plain = solve_knights_tour(n, use_warnsdorff=False)
    print("Solved:", board_plain is not None)
    print("Squares tried:", stats_plain["squares_tried"])
    print("Backtracks needed:", stats_plain["backtracks"])

    print(f"\nSolving Knight's Tour on a {n}x{n} board WITH Warnsdorff pruning...")
    board_pruned, stats_pruned = solve_knights_tour(n, use_warnsdorff=True)
    print("Solved:", board_pruned is not None)
    print("Squares tried:", stats_pruned["squares_tried"])
    print("Backtracks needed:", stats_pruned["backtracks"])

    if board_pruned is not None:
        print("\nFinal board (numbers show the order each square was visited):")
        print_board(board_pruned)

    print(f"\nPruning cut backtracks from {stats_plain['backtracks']} down to {stats_pruned['backtracks']}")