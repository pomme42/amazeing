import random
from typing import Generator

from .base_maze_generator import BaseMazeGenerator
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import ALL_DIRECTIONS, Direction


class HuntKillGenerator(BaseMazeGenerator):
    def __init__(self, config: Config) -> None:
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(config.WIDTH)]
            for _ in range(config.HEIGHT)
        ]
        self.visited_squares: set[tuple[int, int]] = set()

    @classmethod
    def is_valid_for_config(cls, config: Config) -> bool:
        return config.PERFECT

    def _hunt(
        self, curr_x: int, curr_y: int, dir: Direction
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        # if dir == Direction.DOWN:
        #     self.grid[curr_y][curr_x] = (
        #         self.grid[curr_y][curr_x] & Cell.SOUTH_OPEN
        #     )
        # else:
        #     self.grid[curr_y][curr_x] = (
        #         self.grid[curr_y][curr_x] & Cell.EAST_OPEN
        #     )
        # yield ((curr_x, curr_y), dir)
        directions = [direction for direction in ALL_DIRECTIONS]
        i = 0
        temp_x = curr_x
        temp_y = curr_y
        if (
            self.get_pos_from_direction((temp_x, temp_y), dir)
        ) in self.visited_squares:
            return
        self._open_wall((temp_x, temp_y), dir)
        yield ((temp_x, temp_y), dir)
        temp_x, temp_y = self.get_pos_from_direction((temp_x, temp_y), dir)
        while True:
            unable = 0
            for direction in directions:
                if (
                    self.is_direction_available((temp_x, temp_y), direction)
                    or not self._is_pos_in_grid(
                        self.get_pos_from_direction(
                            (temp_x, temp_y), direction
                        )
                    )
                    or self.grid[temp_y + direction[1]][temp_x + direction[0]]
                    != Cell.ALL_CLOSED
                    or self.get_pos_from_direction((temp_x, temp_y), direction)
                    in self.visited_squares
                ):
                    unable += 1
                else:
                    dir = direction
                    break
            if unable == 4:
                break
            self._open_wall((temp_x, temp_y), direction)
            yield ((temp_x, temp_y), direction)
            temp_x, temp_y = self.get_pos_from_direction((temp_x, temp_y), dir)
            random.shuffle(directions)
            i += 1

    def _hnk(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        if len(self.visited_squares) != 0:
            for event in self.open_extra_cells_42():
                yield event
        for curr_y in range(self.config.HEIGHT):
            for curr_x in range(self.config.WIDTH):
                if (curr_x, curr_y) not in self.visited_squares:
                    if (
                        curr_y != self.config.HEIGHT - 1
                        and self.grid[curr_y + 1][curr_x] == Cell.ALL_CLOSED
                    ):
                        for event in self._hunt(
                            curr_x, curr_y, Direction.DOWN
                        ):
                            yield event
                    if (
                        curr_x != self.config.WIDTH - 1
                        and self.grid[curr_y][curr_x + 1] == Cell.ALL_CLOSED
                    ):
                        for event in self._hunt(
                            curr_x, curr_y, Direction.RIGHT
                        ):
                            yield event
        if len(self.visited_squares) != 0:
            for event in self.release_walls():
                yield event

    def release_walls(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        x = (self.config.WIDTH - 1) // 2
        y = (self.config.HEIGHT - 1) // 2
        extra_cells = [
            (x, y),
            (x, y + 1),
            (x, y + 2),
            (x + 1, y - 1),
            (x + 2, y - 1),
            (x + 2, y + 1),
            (x + 3, y + 1),
        ]
        self._open_wall(extra_cells[0], Direction.UP)
        yield (extra_cells[0], Direction.UP)
        self._open_wall(extra_cells[3], Direction.LEFT)
        yield (extra_cells[3], Direction.LEFT)
        self._open_wall(extra_cells[6], Direction.RIGHT)
        yield (extra_cells[6], Direction.RIGHT)

    def open_extra_cells_42(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        x = (self.config.WIDTH - 1) // 2
        y = (self.config.HEIGHT - 1) // 2
        extra_cells = [
            (x, y),
            (x, y + 1),
            (x, y + 2),
            (x + 1, y - 1),
            (x + 2, y - 1),
            (x + 2, y + 1),
            (x + 3, y + 1),
        ]
        self._open_wall(extra_cells[1], Direction.UP)
        yield (extra_cells[1], Direction.UP)
        self._open_wall(extra_cells[2], Direction.UP)
        yield (extra_cells[2], Direction.UP)
        self._open_wall(extra_cells[4], Direction.LEFT)
        yield (extra_cells[4], Direction.LEFT)
        self._open_wall(extra_cells[5], Direction.RIGHT)
        yield (extra_cells[5], Direction.RIGHT)

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        random.seed(self.config.SEED)
        self.visited_squares = set(self.config.get_cells_42())
        return self._hnk()
