import abc
from collections import deque
from typing import Generator

from .base_maze import BaseMaze
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import Direction
from .maze import Maze


class BaseMazeGenerator(BaseMaze, abc.ABC):
    """
    abstract class inheriting from BaseMaze
    defining abstract methods such as:
    - get_maze_generator
    - is_valid_for_config
    and some useful methods such as:
    - _open_wall
    - generate_maze
    """

    @abc.abstractmethod
    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        generates a maze
        yielding each time the walls one by one
        each time after destroying them
        """
        ...

    @classmethod
    @abc.abstractmethod
    def is_valid_for_config(self, config: Config) -> bool:
        """
        check whether this strategy works for the given config
        """
        ...

    def _open_wall(
        self, pos: tuple[int, int], direction: Direction | None
    ) -> None:
        """
        gets a position (x, y) and a direction
        then toggles the wall in the grid representation
        such that it stays coherent between each cell
        (if a cell has no wall on its right,
        then the cell on its right should not have a wall on its left)
        if no direction, does nothing
        """
        if direction is None:
            return
        if direction == Direction.UP:
            self.grid[pos[1]][pos[0]] ^= Cell.NORTH_CLOSED
            self.grid[pos[1] - 1][pos[0]] ^= Cell.SOUTH_CLOSED
        elif direction == Direction.LEFT:
            self.grid[pos[1]][pos[0]] ^= Cell.WEST_CLOSED
            self.grid[pos[1]][pos[0] - 1] ^= Cell.EAST_CLOSED
        elif direction == Direction.DOWN:
            self.grid[pos[1]][pos[0]] ^= Cell.SOUTH_CLOSED
            self.grid[pos[1] + 1][pos[0]] ^= Cell.NORTH_CLOSED
        elif direction == Direction.RIGHT:
            self.grid[pos[1]][pos[0]] ^= Cell.EAST_CLOSED
            self.grid[pos[1]][pos[0] + 1] ^= Cell.WEST_CLOSED

    def generate_maze(self) -> Maze:
        """
        creates a generator using self.get_maze_generator
        and immediately consumes it
        returning the resulting Maze
        raises a MazeGeneratorError if none found
        """
        maze_generator = self.get_maze_generator()
        deque(maze_generator, maxlen=0)
        return Maze(self.grid, self.config)
