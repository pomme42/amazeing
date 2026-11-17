import abc
from collections import deque
from typing import Generator

from ..base_maze import BaseMaze
from ..cell import Cell
from ..config import Config
from ..direction import Direction
from ..maze import Maze


class MazeGenerator(BaseMaze, abc.ABC):
    @abc.abstractmethod
    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]: ...

    @classmethod
    @abc.abstractmethod
    def is_valid_for_config(self, config: Config) -> bool: ...

    def _open_wall(
        self, pos: tuple[int, int], direction: Direction | None
    ) -> None:
        if direction is None:
            return
        if direction == Direction.UP:
            self.grid[pos[1]][pos[0]] ^= Cell.SOUTH_CLOSED
            self.grid[pos[1] + 1][pos[0]] ^= Cell.NORTH_CLOSED
        elif direction == Direction.LEFT:
            self.grid[pos[1]][pos[0]] ^= Cell.EAST_CLOSED
            self.grid[pos[1]][pos[0] + 1] ^= Cell.WEST_CLOSED
        elif direction == Direction.DOWN:
            self.grid[pos[1]][pos[0]] ^= Cell.NORTH_CLOSED
            self.grid[pos[1] - 1][pos[0]] ^= Cell.SOUTH_CLOSED
        elif direction == Direction.RIGHT:
            self.grid[pos[1]][pos[0]] ^= Cell.WEST_CLOSED
            self.grid[pos[1]][pos[0] - 1] ^= Cell.EAST_CLOSED

    def generate_maze(self) -> Maze:
        maze_generator = self.get_maze_generator()
        deque(maze_generator, maxlen=0)
        return Maze(self.grid, self.config)

    def get_cells_42(self) -> list[tuple[int, int]]:
        if self.config.WIDTH < 9 or self.config.HEIGHT < 7:
            return []
        x = (self.config.WIDTH - 1) // 2
        y = (self.config.HEIGHT - 1) // 2
        cells: list[tuple[int, int]] = [
            (x - 1, y),
            (x - 2, y),
            (x - 3, y),
            (x + 1, y),
            (x + 2, y),
            (x + 3, y),
            (x - 1, y + 1),
            (x - 1, y + 2),
            (x - 3, y - 1),
            (x - 3, y - 2),
            (x + 1, y + 1),
            (x + 1, y + 2),
            (x + 2, y + 2),
            (x + 3, y + 2),
            (x + 3, y - 1),
            (x + 1, y - 2),
            (x + 2, y - 2),
            (x + 3, y - 2),
        ]
        return cells
