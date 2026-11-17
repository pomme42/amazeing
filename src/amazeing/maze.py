from .base_maze import BaseMaze
from .cell import Cell
from .config import Config
from .direction import Direction


class Maze(BaseMaze):
    def __init__(self, grid: list[list[Cell]], config: Config):
        super().__init__(grid, config)
        self.path: list[Direction] | None = None

    def is_direction_available(
        self, pos: tuple[int, int], direction: Direction
    ) -> bool:
        x, y = pos
        if direction == Direction.UP:
            return self.grid[y][x] & Cell.NORTH_CLOSED == 0
        if direction == Direction.RIGHT:
            return self.grid[y][x] & Cell.EAST_CLOSED == 0
        if direction == Direction.DOWN:
            return self.grid[y][x] & Cell.SOUTH_CLOSED == 0
        if direction == Direction.LEFT:
            return self.grid[y][x] & Cell.WEST_CLOSED == 0
        return False

    def get_neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        neighbors: list[tuple[int, int]] = []
        for direction in self._get_directions():
            if self.is_direction_available(pos, direction):
                neighbors.append(self.get_pos_from_direction(pos, direction))
        return neighbors

    def get_path(self) -> list[Direction]:
        return self.path
