import random
from typing import Generator

from .base_maze_generator import BaseMazeGenerator
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import ALL_DIRECTIONS, Direction


class KruskalGenerator(BaseMazeGenerator):
    """
    uses a randomised version of the Kruskal's algorithm
    to generate a maze
    it stores a set for each cell containing only themself
    and a list of all the walls
    it shuffles the latter
    then goes through them one by one
    if the two cells seperatated by the wall are from different cells
        it destroys the wall
        then goes to the next one
    """

    def __init__(self, config: Config) -> None:
        """
        initialises the generator
        sets the config
        sets the grid as fully filled with walls
        initialise the cell sets as a dictionnary,
            key: cell position
            value: set(cell position)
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
        self.cell_sets: dict[tuple[int, int], set[tuple[int, int]]] = {
            (x, y): set([(x, y)])
            for x in range(config.WIDTH)
            for y in range(config.HEIGHT)
        }
        self.walls: list[tuple[tuple[int, int], Direction]] = []

    def fill_walls(self) -> None:
        """
        fills the self.walls with all the possible walls
        except those from the outer border
        and those that are part of the 42 pattern
        assumes self.walls to be empty
        """
        cells_42 = self.config.get_cells_42()
        for x in range(self.config.WIDTH):
            for y in range(self.config.HEIGHT):
                for direction in ALL_DIRECTIONS:
                    neighbor = self.get_pos_from_direction((x, y), direction)
                    if (
                        not self._is_pos_in_grid(neighbor)
                        or (x, y) in cells_42
                        or neighbor in cells_42
                    ):
                        continue
                    self.walls.append(((x, y), direction))

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool:
        """
        checks if the kruskal strategy is valid for the given config
        returns True if so, False otherwise
        the strategy is valid if the perfect setting is set to True
        """
        return config.PERFECT

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        uses a randomised version of the Kruskal's algorithm
        to generate a maze
        it stores a set for each cell containing only themself
        and a list of all the walls
        it shuffles the latter
        then goes through them one by one
        if the two cells seperatated by the wall are from different cells
            it destroys the wall, yields it then merge those two sets
        """
        random.seed(self.config.SEED)
        self.fill_walls()
        random.shuffle(self.walls)
        for wall in self.walls:
            current = wall[0]
            neighbor = self.get_pos_from_direction(*wall)
            if neighbor in self.cell_sets[current]:
                continue
            self._open_wall(*wall)
            yield wall
            self.cell_sets[current] |= self.cell_sets[neighbor]
            for pos in self.cell_sets[neighbor]:
                self.cell_sets[pos] = self.cell_sets[current]
