import random
import time
from typing import Generator

from .base_maze_generator import BaseMazeGenerator
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import ALL_DIRECTIONS, Direction


class PrimGenerator(BaseMazeGenerator):
    """
    uses a randomised version of Prim's algorithm
    which takes a random cell from the grid
    adds its walls to the list of walls
    while there are walls in the list
        pops a random wall from the list
        if only one cell next to the wall is visited then
            removes the wall
            adds the walls of the unvisited cell to the list
            adds the unvisited cell to the visited ones
    """

    def __init__(self, config: Config) -> None:
        """
        initialises the generator
        sets the config
        sets the grid as fully filled with walls
        initialise the visited_squares as an empty set
        initialise the list of walls as an empty list
        raises an ValueError if the config is not valid for this generator
        """
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(config.WIDTH)]
            for _ in range(config.HEIGHT)
        ]
        self.visited_squares: set[tuple[int, int]] = set()
        self.walls: list[tuple[tuple[int, int], Direction]] = []

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool:
        """
        checks if the prim strategy is valid for the given config
        returns True if so, False otherwise
        the strategy is valid if the perfect setting is set to True
        """
        return config.PERFECT

    def get_random_cell(self) -> tuple[int, int]:
        """
        returns a random position from the grid
        that is not part of the 42 pattern
        """
        pos = (
            random.randint(0, self.config.WIDTH),
            random.randint(0, self.config.HEIGHT),
        )
        cells_42 = self.config.get_cells_42()
        while pos in cells_42:
            pos = (
                random.randint(0, self.config.WIDTH),
                random.randint(0, self.config.HEIGHT),
            )
        return pos

    def pop_random_wall(self) -> tuple[tuple[int, int], Direction]:
        """
        takes a random element from the wall list
        swap it with the last one
        and pops it
        returning it
        """
        i = random.randint(0, len(self.walls) - 1)
        self.walls[i], self.walls[-1] = self.walls[-1], self.walls[i]
        return self.walls.pop()

    def add_cell_walls(self, cell: tuple[int, int]) -> None:
        """
        takes a cell (x, y)
        adds the walls of the cell to the list of walls (self.walls) if
        - the wall is not part of the outer border
        - the wall is not part of the 42 pattern
        """
        cells_42 = self.config.get_cells_42()
        for direction in ALL_DIRECTIONS:
            neighbor = self.get_pos_from_direction(cell, direction)
            if not self._is_pos_in_grid(neighbor):
                continue
            if neighbor in cells_42:
                continue
            self.walls.append((cell, direction))

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        generates a maze using a randomised version of Prim's algorithm
        yielding each time the walls one by one
        each time after destroying them
        the strategy is as such:
        takes a random cell from the grid
        adds its walls to the list of walls
        while there are walls in the list
            pops a random wall from the list
            if only one cell next to the wall is visited then
                removes the wall
                adds the walls of the unvisited cell to the list
                adds the unvisited cell to the visited ones
        """
        t = time.time()
        starting_cell = self.get_random_cell()
        self.visited_squares.add(starting_cell)
        self.add_cell_walls(starting_cell)
        while self.walls:
            wall = self.pop_random_wall()
            neighboring_cell = self.get_pos_from_direction(*wall)
            if (
                wall[0] in self.visited_squares
                and neighboring_cell in self.visited_squares
            ):
                continue
            self.visited_squares.add(neighboring_cell)
            self.add_cell_walls(neighboring_cell)
            self._open_wall(*wall)
            yield wall
        print(time.time() - t)
