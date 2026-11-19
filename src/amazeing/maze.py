from .base_maze import BaseMaze
from .cell import Cell
from .config import Config
from .direction import Direction


class Maze(BaseMaze):
    def __init__(self, grid: list[list[Cell]], config: Config):
        super().__init__(config)
        self.grid = grid
        self.path: list[Direction] | None = None

    def get_neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        neighbors: list[tuple[int, int]] = []
        for direction in self._get_directions():
            if self.is_direction_available(pos, direction):
                neighbors.append(self.get_pos_from_direction(pos, direction))
        return neighbors
