import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task3_algorithmic_strategies"))

from backtracking_knights_tour import solve_knights_tour


def is_valid_tour(board, n):
    # checks every square 0..n*n-1 appears exactly once
    seen = set()
    for row in board:
        for cell in row:
            assert cell not in seen  # no square visited twice
            seen.add(cell)
    return seen == set(range(n * n))


def test_small_board_solves_with_warnsdorff():
    board, stats = solve_knights_tour(5, use_warnsdorff=True)
    assert board is not None
    assert is_valid_tour(board, 5)


def test_small_board_solves_without_warnsdorff():
    board, stats = solve_knights_tour(5, use_warnsdorff=False)
    assert board is not None
    assert is_valid_tour(board, 5)


def test_warnsdorff_needs_fewer_or_equal_backtracks():
    # Warnsdorff's rule is a heuristic ordering, not a different algorithm -
    # it should never need MORE backtracking than trying moves in plain order.
    _, stats_plain = solve_knights_tour(5, use_warnsdorff=False)
    _, stats_pruned = solve_knights_tour(5, use_warnsdorff=True)
    assert stats_pruned["backtracks"] <= stats_plain["backtracks"]


def test_starts_at_top_left():
    board, _ = solve_knights_tour(5, use_warnsdorff=True)
    assert board[0][0] == 0  # move 0 is always the starting square


if __name__ == "__main__":
    test_small_board_solves_with_warnsdorff()
    test_small_board_solves_without_warnsdorff()
    test_warnsdorff_needs_fewer_or_equal_backtracks()
    test_starts_at_top_left()
    print("All Knight's Tour tests passed.")