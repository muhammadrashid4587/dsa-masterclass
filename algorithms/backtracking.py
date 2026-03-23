"""
Backtracking — Explore all possibilities, pruning invalid paths.

Pattern:
1. Choose: make a choice
2. Explore: recurse with that choice
3. Unchoose: undo the choice (backtrack)

If at any point we know the current path can't lead to a valid solution,
we prune (stop exploring) and backtrack immediately.
"""


def n_queens(n: int) -> list[list[str]]:
    """
    Place N queens on an NxN board so no two attack each other.

    Queens attack on rows, columns, and both diagonals.
    We place one queen per row, trying each column.
    """
    solutions = []
    board = [["." for _ in range(n)] for _ in range(n)]

    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col

    def backtrack(row):
        if row == n:
            solutions.append(["".join(r) for r in board])
            return

        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue

            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            backtrack(row + 1)

            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return solutions


def sudoku_solver(board: list[list[int]]) -> bool:
    """
    Solve a 9x9 Sudoku puzzle in-place. 0 = empty cell.

    Constraint propagation + backtracking.
    For each empty cell, try digits 1-9 that don't violate constraints.
    """
    def is_valid(row, col, num):
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        box_r, box_c = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_r, box_r + 3):
            for j in range(box_c, box_c + 3):
                if board[i][j] == num:
                    return False
        return True

    def solve():
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    for num in range(1, 10):
                        if is_valid(i, j, num):
                            board[i][j] = num
                            if solve():
                                return True
                            board[i][j] = 0
                    return False
        return True

    return solve()


def permutations(nums: list) -> list[list]:
    """Generate all permutations. O(n! * n)."""
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i + 1:])
            path.pop()

    backtrack([], nums)
    return result


def subsets(nums: list) -> list[list]:
    """Generate all subsets (power set). O(2^n)."""
    result = []

    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()

    backtrack(0, [])
    return result


def word_search(board: list[list[str]], word: str) -> bool:
    """Find if word exists in 2D grid (adjacent cells, no reuse)."""
    rows, cols = len(board), len(board[0])

    def dfs(r, c, idx):
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
            return False

        temp = board[r][c]
        board[r][c] = "#"  # Mark visited

        found = any(
            dfs(r + dr, c + dc, idx + 1)
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]
        )

        board[r][c] = temp  # Unmark
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
