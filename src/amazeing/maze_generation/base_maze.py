import abc
import random

from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import ALL_DIRECTIONS, Direction


class BaseMaze(abc.ABC):
    """
    base maze class
    meant to be used for Maze and for BaseMazeGenerator
    contains useful methods for both uses:
    - generating mazes
    - navigating already builed mazes
    contains a grid as a 2d matrix of cell
    and a config
    """

    def __init__(self, config: Config):
        """
        takes a config
        initialise the grid as 2d matrix of cell
        sets all cells as having 4 walls by default
        """
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(config.WIDTH)]
            for _ in range(config.HEIGHT)
        ]
        self.config = config

    def is_direction_available(
        self, pos: tuple[int, int], direction: Direction
    ) -> bool:
        """
        takes a position (x, y) and a direction
        returns True if there is no wall blocking the way
        False otherwise
        """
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

    def _is_pos_in_grid(self, pos: tuple[int, int]) -> bool:
        """
        gets a position (x, y)
        returns True if the position is inside the grid
        False otherwise
        """
        x, y = pos
        if x < 0 or y < 0 or x >= self.config.WIDTH or y >= self.config.HEIGHT:
            return False
        return True

    def _get_random_directions(self) -> list[Direction]:
        """
        returns the list of directions in a random order
        """
        directions = self._get_directions()
        random.shuffle(directions)
        return directions

    def get_pos_from_direction(
        self, pos: tuple[int, int], direction: Direction
    ) -> tuple[int, int]:
        """
        takes a position (x, y) and a direction
        and returns the position (x, y) after going that direction
        """
        x1, y1 = pos
        x2, y2 = direction
        return (x1 + x2, y1 + y2)

    def _get_directions(self) -> list[Direction]:
        """
        returns a copy of the list of all the directions
        """
        return [direction for direction in ALL_DIRECTIONS]

    def get_directions_from_nodes(
        self, src: tuple[int, int], dest: tuple[int, int]
    ) -> Direction:
        """
        takes two positions (x, y)
        returns the direction to go from the first one to the last one
        raises a ValueError if it doesn't find one
        the positions are assumed to be next to each other
        """
        xa, ya = src
        xb, yb = dest
        if xa == xb and ya == yb - 1:
            return Direction.UP
        if xa == xb + 1 and ya == yb:
            return Direction.RIGHT
        if xa == xb and ya == yb + 1:
            return Direction.DOWN
        if xa == xb - 1 and ya == yb:
            return Direction.LEFT
        raise ValueError(
            "couldn't fine the direction from the nodes: "
            + f"({xa}, {ya}), ({xb}, {yb})"
        )
