import random
from typing import Generator, Optional, TypeVar

from ..cell import Cell
from ..config import Config
from ..direction import ALL_DIRECTIONS, Direction
from .maze_generator import MazeGenerator

T = TypeVar("T")
MIN_SIZE = 3


def merge_generators(
    *generators: Generator[T, None, None],
) -> Generator[T, None, None]:
    for generator in generators:
        for value in generator:
            yield value


class PommeGenerator(MazeGenerator):
    def __init__(self, config: Config) -> None:
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]

    def _is_wall_valid_for_destruction(
        self, wall: tuple[tuple[int, int], Direction]
    ) -> bool:
        pos, direction = wall
        if pos in self.config.get_cells_42():
            return False
        if (
            pos[0] + direction.value[0],
            pos[1] + direction.value[1],
        ) in self.config.get_cells_42():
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

    def empty_square(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        walls: list[tuple[tuple[int, int], Direction]] = []
        for x in range(left, right):
            for y in range(top, bottom):
                walls.append(((x, y), Direction.RIGHT))
                walls.append(((x, y), Direction.DOWN))
        for x in range(left, right):
            walls.append(((x, bottom), Direction.RIGHT))
        for y in range(top, bottom):
            walls.append(((right, y), Direction.DOWN))
        for wall in filter(self._is_wall_valid_for_destruction, walls):
            self._open_wall(wall[0], wall[1])
            yield wall

    def three_three_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        x = (right + left) // 2
        y = (bottom + top) // 2
        directions = random.sample(ALL_DIRECTIONS, k=2)
        walls = map(lambda direction: ((x, y), direction), directions)
        for wall in walls:
            self._open_wall(wall[0], wall[1])
            yield wall

    def two_three_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        x = (left + right) // 2
        y = top
        wall = ((x, y), Direction.DOWN)
        self._open_wall(*wall)
        yield wall

    def three_two_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        x = left
        y = (bottom + top) // 2
        wall = ((x, y), Direction.RIGHT)
        self._open_wall(*wall)
        yield wall

    def does_subsquare_contains_42(
        self, top: int, bottom: int, left: int, right: int
    ) -> bool:
        cells_42 = self.config.get_cells_42()
        for x in range(left, right + 1):
            for y in range(top, bottom + 1):
                if (x, y) in cells_42:
                    return True
        return False

    def _dfs(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        generators = [self.empty_square(top, bottom, left, right)]
        if self.does_subsquare_contains_42(top, bottom, left, right):
            pass
        elif bottom - top == 2 and right - left == 2:
            generators.append(
                self.three_three_generator(top, bottom, left, right)
            )
        elif bottom - top == 2 and right - left == 1:
            generators.append(
                self.three_two_generator(top, bottom, left, right)
            )
        elif bottom - top == 1 and right - left == 2:
            generators.append(
                self.two_three_generator(top, bottom, left, right)
            )
        return merge_generators(*generators)

    def get_wall_range(
        self,
        top: int,
        bottom: int,
        left: int,
        right: int,
        direction: Direction,
    ) -> list[tuple[tuple[int, int], Direction]]:
        walls = []
        for y in range(top, bottom + 1):
            for x in range(left, right + 1):
                walls.append(((x, y), direction))
        return list(filter(self._is_wall_valid_for_destruction, walls))

    def get_random_wall_in_range(
        self,
        top: int,
        bottom: int,
        left: int,
        right: int,
        direction: Direction,
    ) -> Optional[tuple[tuple[int, int], Direction]]:
        walls = self.get_wall_range(top, bottom, left, right, direction)
        if not walls:
            return None
        return random.choice(walls)

    def merge_mazes(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        walls: list[Optional[tuple[tuple[int, int], Direction]]] = []
        if bottom - top >= MIN_SIZE and right - left >= MIN_SIZE:
            # right wall of top left square
            x = (left + right) // 2
            wall = self.get_random_wall_in_range(
                top, (top + bottom) // 2, x, x, Direction.RIGHT
            )
            walls.append(wall)
            # bottom wall of top left square
            y = (top + bottom) // 2
            wall = self.get_random_wall_in_range(
                y, y, left, (left + right) // 2, Direction.DOWN
            )
            walls.append(wall)
            # left wall of bottom right square
            x = (left + right) // 2 + 1
            wall = self.get_random_wall_in_range(
                (top + bottom) // 2 + 1, bottom, x, x, Direction.LEFT
            )
            walls.append(wall)
            # top wall of bottom right square
            y = (top + bottom) // 2 + 1
            wall = self.get_random_wall_in_range(
                y, y, (left + right) // 2 + 1, right, Direction.UP
            )
            walls.append(wall)
        elif bottom - top >= MIN_SIZE:
            # bottom wall of top square
            y = (top + bottom) // 2
            wall = self.get_random_wall_in_range(
                y, y, left, right, Direction.DOWN
            )
            walls.append(wall)
        elif right - left >= MIN_SIZE:
            # right wall of left square
            x = (left + right) // 2
            wall = self.get_random_wall_in_range(
                top, bottom, x, x, Direction.RIGHT
            )
            walls.append(wall)
        for wall in walls:
            if wall:
                self._open_wall(*wall)
                yield wall

    def _get_maze_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]
        if bottom - top >= MIN_SIZE and right - left >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    left,
                    ((left + right) // 2),
                ),
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    ((left + right) // 2) + 1,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    ((left + right) // 2) + 1,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    left,
                    ((left + right) // 2),
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        elif bottom - top >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    left,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    left,
                    right,
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        elif right - left >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    bottom,
                    left,
                    ((left + right) // 2) + 1,
                ),
                self._get_maze_generator(
                    top,
                    bottom,
                    ((left + right) // 2),
                    right,
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        return self._dfs(top, bottom, left, right)

    def dumb_remove_deadends(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell.bit_count() < 3:
                    continue
                for direction in ALL_DIRECTIONS:
                    wall = ((x, y), direction)
                    if (
                        self._is_wall_valid_for_destruction(wall)
                        and cell.bit_count() >= 3
                    ):
                        self._open_wall(*wall)
                        yield wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        random.seed(self.config.SEED)
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]
        base_maze_generator = self._get_maze_generator(
            0,
            self.config.HEIGHT - 1,
            0,
            self.config.WIDTH - 1,
        )
        return merge_generators(
            base_maze_generator, self.dumb_remove_deadends()
        )

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool:
        return True
