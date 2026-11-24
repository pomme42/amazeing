from collections import deque
from typing import Generator, Optional, Type

from .back_tracking_generator import BackTrackingGenerator
from .base_maze_generator import BaseMazeGenerator
from .config.base_config import Algorithm
from .config.base_config import BaseConfig as Config
from .direction import Direction
from .divide_and_conquer_generator import DivideAndConquerGenerator
from .hun_kill_generator import HuntKillGenerator
from .kruskal_generator import KruskalGenerator
from .maze import Maze
from .prim_generator import PrimGenerator
from .wall_divide_and_conquer_generator import WallDivideAndConquerGenerator


class MazeGeneratorError(Exception):
    """
    Error that occurs when failing to generate the maze
    currently only due to not finding a valid maze generator
    """

    pass


MAZE_GENERATORS: list[Type[BaseMazeGenerator]] = [
    KruskalGenerator,
    PrimGenerator,
    HuntKillGenerator,
    BackTrackingGenerator,
    WallDivideAndConquerGenerator,
    DivideAndConquerGenerator,
]


def algorithm_to_generator(algorithm: Algorithm) -> type[BaseMazeGenerator]:
    """
    takes an algorithm as an enum.
    returns the appropriate maze generator class
    which will use that algorithm to generate the maze.
    """
    if algorithm == Algorithm.HUNTKILL:
        return HuntKillGenerator
    if algorithm == Algorithm.BACKTRACKING:
        return BackTrackingGenerator
    if algorithm == Algorithm.DIVIDEANDCONQUER:
        return DivideAndConquerGenerator
    if algorithm == Algorithm.PRIM:
        return PrimGenerator
    if algorithm == Algorithm.KRUSKAL:
        return KruskalGenerator
    else:
        return WallDivideAndConquerGenerator


class MazeGenerator(Maze):
    """
    generates mazes.
    must not be used for generating multiple mazes at the same time
    but one after the other is fine.
    maze_generators contains the different Maze generators
    that it will use to generate the maze.
    grid contains the content of the maze at its current state
    or final if generate_maze is used instead of get_maze_generator
    """

    def __init__(
        self,
        config: Config,
        maze_generators: Optional[list[Type[BaseMazeGenerator]]] = None,
    ) -> None:
        """
        initiate the grid to empty
        for the maze generators it takes first if present
        the algorithm or list of algorithm from the config
        that it turns to a list of generators,
        if it's not present
        then it takes the list of generator passed as an argument
        then the list of all the generators in that order:
        (
            KruskalGenerator,
            PrimGenerator,
            HuntKillGenerator,
            BackTrackingGenerator,
            WallDivideAndConquerGenerator,
            DivideAndConquerGenerator,
        )
        """
        self.config = config
        if type(config.ALGORITHM) is Algorithm:
            self.maze_generators = [algorithm_to_generator(config.ALGORITHM)]
        elif type(config.ALGORITHM) is list:
            self.maze_generators = list(
                map(
                    algorithm_to_generator,
                    config.ALGORITHM,
                )
            )
        else:
            self.maze_generators = maze_generators or MAZE_GENERATORS
        self.grid = []

    def _get_valid_maze_generator(self) -> Optional[Type[BaseMazeGenerator]]:
        """
        takes the first generator class in maze_generators
        that is valid for the config, returns None if none found
        """
        for generator in self.maze_generators:
            if not generator.is_valid_for_config(self.config):
                continue
            return generator
        return None

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the first generator class in maze_generators
        that is valid for the config and uses it to create a generator
        that is returned from the method
        raise a MazeGeneratorError if none found
        """
        generator = self._get_valid_maze_generator()
        if not generator:
            raise MazeGeneratorError(
                "failed to find a fitting generator for the given config"
            )
        maze_generator = generator(self.config)
        self.grid = maze_generator.grid
        return maze_generator.get_maze_generator()

    def generate_maze(self) -> Maze:
        """
        takes the first generator class in maze_generators
        that is valid for the config, uses it to create a generator
        and immediately consumes it
        returns the resulting Maze
        raise a MazeGeneratorError if none found
        """
        generator = self._get_valid_maze_generator()
        if not generator:
            raise MazeGeneratorError(
                "failed to find a fitting generator for the given config"
            )
        maze_generator = generator(self.config)
        deque(maze_generator.get_maze_generator(), maxlen=0)
        self.grid = maze_generator.grid
        return Maze(maze_generator.grid, maze_generator.config)
