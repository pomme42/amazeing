import abc
import random

from .cell import Cell
from .config import Config
from .direction import ALL_DIRECTIONS, Direction


class BaseMaze(abc.ABC):
    def __init__(self, grid: list[list[Cell]], config: Config):
        self.grid = grid
        self.config = config

    def _is_pos_in_grid(self, pos: tuple[int, int]) -> bool:
        x, y = pos
        if x < 0 or y < 0 or x >= self.config.WIDTH or y >= self.config.HEIGHT:
            return False
        return True

    def _get_random_directions(self) -> list[Direction]:
        directions = [direction for direction in ALL_DIRECTIONS]
        random.shuffle(directions)
        return directions
