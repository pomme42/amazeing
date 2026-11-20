import random
from typing import Generator

from ..cell import Cell
from ..config import Config
from ..direction import Direction
from .base_maze_generator import BaseMazeGenerator


class BackTrackingGenerator(BaseMazeGenerator):
    """
    generates mazes
    with the following strategy:
    starts from a random cell, using dfs to go through every cell
    a maximum of one time
    and every time it goes from one cell to another
    it breaks the wall between them
    creating a maze with no loops where every cell is accessible from
    every other cells
    """

    def __init__(self, config: Config) -> None:
        """
        initialises the generator
        sets the config
        sets the grid as fully filled with walls
        raises an ValueError if the config is not valid for this generator
        initialise the visited_squares as an empty set
        """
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
        """
        check whether the backtracking strategy is valid given the config
        returns True if the PEFECT setting is set to true
        false otherwise
        """
        return config.PERFECT

    def _dfs(
        self,
        pos: tuple[int, int],
        direction: Direction | None,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        explore the grid using dfs
        yielding the walls it goes through one by one
        just after destroying them
        """
        stack = [(pos, direction)]
        while stack:
            pos, direction = stack.pop()
            if pos in self.visited_squares or not self._is_pos_in_grid(pos):
                continue
            self.visited_squares.add(pos)
            if direction:
                wall = (pos, Direction((-direction[0], -direction[1])))
                self._open_wall(*wall)
                yield (wall)
            for direction in self._get_random_directions():
                x = pos[0] + direction.value[0]
                y = pos[1] + direction.value[1]
                stack.append(((x, y), direction))

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        sets the seed as the one from the config
        then starts from a random cell, using dfs to go through every cell
        a maximum of one time
        and every time it goes from one cell to another
        it destroys the wall between them and then yields it
        creating a maze with no loops where every cell is accessible from
        every other cells
        """
        random.seed(self.config.SEED)
        self.visited_squares = set(self.config.get_cells_42())
        starting_x = random.randint(0, self.config.WIDTH - 1)
        starting_y = random.randint(0, self.config.HEIGHT - 1)
        while (starting_x, starting_y) in self.config.get_cells_42():
            starting_x = random.randint(0, self.config.WIDTH - 1)
            starting_y = random.randint(0, self.config.HEIGHT - 1)
        return self._dfs((starting_x, starting_y), None)
