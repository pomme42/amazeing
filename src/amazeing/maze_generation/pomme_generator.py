import random
from typing import Generator

from ..cell import Cell
from ..config import Config
from ..direction import ALL_DIRECTIONS, Direction
from .maze_generator import MazeGenerator


class PommeGenerator(MazeGenerator):
    def __init__(self, config: Config) -> None:
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid: list[list[Cell]] = []

    def _is_wall_valid(self, wall: tuple[tuple[int, int], Direction]) -> bool:
        pos, direction = wall
        if pos in self.config.get_cells_42():
            return False
        if self.is_direction_available(pos, direction):
            return False
        if pos[0] == 0 and direction == Direction.LEFT:
            return False
        if pos[0] == self.config.WIDTH - 1 and direction == Direction.RIGHT:
            return False
        if pos[1] == 0 and direction == Direction.UP:
            return False
        if pos[1] == self.config.HEIGHT - 1 and direction == Direction.DOWN:
            return False
        return True

    def __get_random_wall(self) -> tuple[tuple[int, int], Direction]:
        return (
            (
                random.randint(0, self.config.WIDTH - 1),
                random.randint(0, self.config.HEIGHT - 1),
            ),
            random.choice(ALL_DIRECTIONS),
        )

    def _get_random_wall(self) -> tuple[tuple[int, int], Direction]:
        wall = self.__get_random_wall()
        while not self._is_wall_valid(wall):
            wall = self.__get_random_wall()
        return wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]
        while True:
            wall = self._get_random_wall()
            print(len(self.grid), len(self.grid[0]))
            print(wall)
            self._open_wall(wall[0], wall[1])
            yield wall

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool:
        return not config.PERFECT
