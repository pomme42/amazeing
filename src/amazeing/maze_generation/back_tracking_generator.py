import random
from typing import Generator

from ..cell import Cell
from ..config import Config
from ..direction import Direction
from .maze_generator import MazeGenerator


class BackTrackingGenerator(MazeGenerator):
    def __init__(self, config: Config) -> None:
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid: list[list[Cell]] = []
        self.visited_squares: set[tuple[int, int]] = set()

    @classmethod
    def is_valid_for_config(cls, config: Config) -> bool:
        return True

    def _dfs(
        self,
        pos: tuple[int, int],
        direction: Direction | None,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        stack = [(pos, direction)]
        while stack:
            pos, direction = stack.pop()
            if pos in self.visited_squares or not self._is_pos_in_grid(pos):
                continue
            self.visited_squares.add(pos)
            if direction:
                self._open_wall(
                    pos, Direction((-direction.value[0], -direction.value[1]))
                )
            yield (pos, direction)
            for direction in self._get_random_directions():
                x = pos[0] + direction.value[0]
                y = pos[1] + direction.value[1]
                stack.append(((x, y), direction))

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        random.seed(self.config.SEED)
        self.visited_squares = set(self.config.get_cells_42())
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]
        starting_x = random.randint(0, self.config.WIDTH - 1)
        starting_y = random.randint(0, self.config.HEIGHT - 1)
        while (starting_x, starting_y) in self.config.get_cells_42():
            starting_x = random.randint(0, self.config.WIDTH - 1)
            starting_y = random.randint(0, self.config.HEIGHT - 1)
        return self._dfs((starting_x, starting_y), None)
