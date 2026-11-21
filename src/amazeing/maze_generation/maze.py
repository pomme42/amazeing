from .base_maze import BaseMaze
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import Direction


class Maze(BaseMaze):
    """
    maze class
    meant to be used when the maze has already been generated
    has a grid which is a 2d matrix of cells
    has a config
    and stores the path so as to not compute it multiple times
    """

    def __init__(self, grid: list[list[Cell]], config: Config):
        """
        initialise the maze
        takes a grid which is a 2d matrix of cells and a config
        and stores the path when computed
        so as to not compute it multiple times
        """
        super().__init__(config)
        self.grid = grid
        self.path: list[Direction] | None = None

    def get_neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        """
        takes a position (x, y)
        returns a list of position (x, y) that can be accessed
        from the starting position in one move without going through walls
        """
        neighbors: list[tuple[int, int]] = []
        for direction in self._get_directions():
            if self.is_direction_available(pos, direction):
                neighbors.append(self.get_pos_from_direction(pos, direction))
        return neighbors
