"""Sudoku generation and validation services."""
from __future__ import annotations
import random
from copy import deepcopy

SIZE = 9
DIFFICULTY_CLUES = {"easy": 40, "medium": 34, "hard": 28}


def valid(board: list[list[int]], row: int, col: int, value: int) -> bool:
    if any(board[row][c] == value for c in range(SIZE) if c != col): return False
    if any(board[r][col] == value for r in range(SIZE) if r != row): return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    return all(board[r][c] != value for r in range(br, br + 3) for c in range(bc, bc + 3) if (r, c) != (row, col))


def _empty(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0: return r, c
    return None


def solve(board: list[list[int]], randomized: bool = False) -> bool:
    spot = _empty(board)
    if not spot: return True
    r, c = spot
    nums = list(range(1, 10))
    if randomized: random.shuffle(nums)
    for n in nums:
        if valid(board, r, c, n):
            board[r][c] = n
            if solve(board, randomized): return True
            board[r][c] = 0
    return False


def count_solutions(board: list[list[int]], limit: int = 2) -> int:
    count = 0
    def search():
        nonlocal count
        if count >= limit: return
        spot = _empty(board)
        if not spot:
            count += 1; return
        r, c = spot
        for n in range(1, 10):
            if valid(board, r, c, n):
                board[r][c] = n; search(); board[r][c] = 0
    search()
    return count


def generate_puzzle(difficulty: str = "medium") -> tuple[list[list[int]], list[list[int]]]:
    if difficulty not in DIFFICULTY_CLUES: raise ValueError("Difficulty must be easy, medium, or hard")
    solution = [[0] * 9 for _ in range(9)]
    solve(solution, randomized=True)
    puzzle = deepcopy(solution)
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    target = DIFFICULTY_CLUES[difficulty]
    for r, c in cells:
        if sum(v != 0 for row in puzzle for v in row) <= target: break
        old = puzzle[r][c]; puzzle[r][c] = 0
        if count_solutions(deepcopy(puzzle)) != 1: puzzle[r][c] = old
    return puzzle, solution


def board_is_valid(board):
    return isinstance(board, list) and len(board) == 9 and all(isinstance(row, list) and len(row) == 9 and all(isinstance(v, int) and 0 <= v <= 9 for v in row) for row in board)
