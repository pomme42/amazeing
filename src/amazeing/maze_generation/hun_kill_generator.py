import random
from typing import Generator

from ..cell import Cell
from ..config import Config
from ..direction import ALL_DIRECTIONS, Direction
from .base_maze_generator import BaseMazeGenerator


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
        self, curr_x: int, curr_y: int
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
        dir = Direction.UP
        i = 0
        temp_x = curr_x
        temp_y = curr_y
        while True:
            unable = 0
            for direction in directions:
                if (
                    temp_y + direction.value[1] >= self.config.HEIGHT
                    or temp_y + direction.value[1] <= -1
                    or temp_x + direction.value[0] >= self.config.WIDTH
                    or temp_x + direction.value[0] <= -1
                    or self.grid[temp_y + direction[1]][temp_x + direction[0]]
                    != Cell.ALL_CLOSED
                    or (temp_x + direction[0], temp_y + direction[1])
                    in self.visited_squares
                ):
                    unable += 1
                else:
                    dir = direction
                    break
            if unable == 4:
                return
            self._open_wall((temp_x, temp_y), direction)
            print((temp_x, temp_y), direction, i)
            yield ((temp_x, temp_y), direction)
            temp_y = temp_y + dir.value[1]
            temp_x = temp_x + dir.value[0]
            random.shuffle(directions)
            i += 1

    def _hnk(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        for curr_y in range(self.config.HEIGHT):
            for curr_x in range(self.config.WIDTH):
                if (curr_x, curr_y) not in self.visited_squares:
                    if (
                        curr_y != self.config.HEIGHT - 1
                        and self.grid[curr_y + 1][curr_x] == Cell.ALL_CLOSED
                    ):
                        for event in self._hunt(curr_x, curr_y):
                            yield event
                    if (
                        curr_x != self.config.WIDTH - 1
                        and self.grid[curr_y][curr_x + 1] == Cell.ALL_CLOSED
                    ):
                        for event in self._hunt(curr_x, curr_y):
                            yield event

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        self.visited_squares = set(self.config.get_cells_42())
        return self._hnk()
