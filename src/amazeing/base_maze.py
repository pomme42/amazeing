import abc
import random

from .cell import Cell
from .config import Config
from .direction import ALL_DIRECTIONS, Direction


class BaseMaze(abc.ABC):
    def __init__(self, config: Config):
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(config.WIDTH)]
            for _ in range(config.HEIGHT)
        ]
        self.config = config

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

    def _is_pos_in_grid(self, pos: tuple[int, int]) -> bool:
        x, y = pos
        if x < 0 or y < 0 or x >= self.config.WIDTH or y >= self.config.HEIGHT:
            return False
        return True

    def _get_random_directions(self) -> list[Direction]:
        directions = [direction for direction in ALL_DIRECTIONS]
        random.shuffle(directions)
        return directions

    def get_pos_from_direction(
        self, pos: tuple[int, int], direction: Direction
    ) -> tuple[int, int]:
        x1, y1 = pos
        x2, y2 = direction.value
        return (x1 + x2, y1 + y2)

    def _get_directions(self) -> list[Direction]:
        return [direction for direction in ALL_DIRECTIONS]

    def get_directions_from_nodes(
        self, src: tuple[int, int], dest: tuple[int, int]
    ) -> Direction:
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
