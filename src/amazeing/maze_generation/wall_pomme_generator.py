import random
from typing import Generator, Optional, TypeVar

from ..cell import Cell
from ..config import Config
from ..direction import ALL_DIRECTIONS, Direction
from ..maze import Maze
from ..solving.bfs import BFS
from .pomme_generator import PommeGenerator

T = TypeVar("T")
MIN_SIZE = 3


def merge_generators(
    *generators: Generator[T, None, None],
) -> Generator[T, None, None]:
    for generator in generators:
        for value in generator:
            yield value


class WallPommeGenerator(PommeGenerator):
    def dumb_add_walls(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        walls = []
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                for direction in ALL_DIRECTIONS:
                    walls.append(((x, y), direction))
        random.shuffle(walls)
        for wall in walls:
            (x, y), direction = wall
            if self.grid[y][x].bit_count() >= 2:
                continue
            if not self.is_direction_available((x, y), direction):
                continue
            if self.grid[y + direction[1]][x + direction[0]].bit_count() >= 2:
                continue
            if random.randint(0, 0) != 0:
                continue
            self._open_wall(*wall)
            result = BFS().solve(
                Maze(self.grid, self.config),
                (x, y),
                (x + direction[0], y + direction[1]),
            )
            if result is None:
                self._open_wall(*wall)
                continue
            yield wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        return merge_generators(
            super().get_maze_generator(), self.dumb_add_walls()
        )
