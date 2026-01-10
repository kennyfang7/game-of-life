# engine.py
# Runs the simulation: counts neighbors + applies rules to generate the next grid.

class Engine:
    def __init__(self, grid, birth=(3,), survive=(2, 3), neighborhood="moore"):
        self.grid = grid
        self.birth = tuple(birth)
        self.survive = tuple(survive)
        self.neighborhood = neighborhood  # "moore" or "von_neumann"

    def _neighbor_offsets(self):
        if self.neighborhood == "von_neumann":
            return [(-1, 0), (1, 0), (0, -1), (0, 1)]
        # default: Moore (8)
        return [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1),
        ]

    def count_neighbors(self, r, c):
        count = 0
        for dr, dc in self._neighbor_offsets():
            count += self.grid.get(r + dr, c + dc)
        return count

    def step(self):
        rows, cols = self.grid.rows, self.grid.cols
        new_cells = [[0 for _ in range(cols)] for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                cell = self.grid.get(r, c)
                n = self.count_neighbors(r, c)

                if cell == 1:
                    new_cells[r][c] = 1 if n in self.survive else 0
                else:
                    new_cells[r][c] = 1 if n in self.birth else 0

        self.grid.cells = new_cells
