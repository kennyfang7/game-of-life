# grid.py
# Stores the grid (2D list of 0/1) and handles boundaries (wrap or dead-edge).

import random


class Grid:
    def __init__(self, rows: int, cols: int, boundary="wrap"):
        self.rows = rows
        self.cols = cols
        self.boundary = boundary  # "wrap" or "dead_edge"
        self.cells = self._empty()

    def _empty(self):
        return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def clear(self):
        self.cells = self._empty()

    def randomize(self, alive_prob: float = 0.3, seed=None):
        if seed is not None:
            random.seed(seed)

        self.cells = [
            [1 if random.random() < alive_prob else 0 for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def get(self, r: int, c: int) -> int:
        """
        Return cell value (0/1) at (r,c).
        - dead_edge: out of bounds = 0
        - wrap: wraps around edges (toroidal)
        """
        if self.boundary == "wrap":
            r %= self.rows
            c %= self.cols
            return self.cells[r][c]

        # default: dead_edge
        if 0 <= r < self.rows and 0 <= c < self.cols:
            return self.cells[r][c]
        return 0

    def set(self, r: int, c: int, value: int):
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.cells[r][c] = 1 if value else 0

    def toggle(self, r: int, c: int):
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.cells[r][c] = 1 - self.cells[r][c]
