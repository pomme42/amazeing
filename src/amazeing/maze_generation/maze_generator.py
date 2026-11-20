from collections import deque
from typing import Generator, Optional, Type

from ..config import Algorithm, Config
from ..direction import Direction
from ..maze import Maze
from .back_tracking_generator import BackTrackingGenerator
from .base_maze_generator import BaseMazeGenerator
from .hun_kill_generator import HuntKillGenerator
from .pomme_generator import PommeGenerator
from .wall_pomme_generator import WallPommeGenerator


class MazeGeneratorError(Exception):
    pass


MAZE_GENERATORS: list[Type[BaseMazeGenerator]] = [
    PommeGenerator,
    BackTrackingGenerator,
    HuntKillGenerator,
    WallPommeGenerator,
]


def algorithm_to_generator(algorithm: Algorithm) -> type[BaseMazeGenerator]:
    if algorithm == Algorithm.HUNTKILL:
        return HuntKillGenerator
    if algorithm == Algorithm.BACKTRACKING:
        return BackTrackingGenerator
    if algorithm == Algorithm.POMME:
        return PommeGenerator
    else:
        return WallPommeGenerator


class MazeGenerator(Maze):
    def __init__(
        self,
        config: Config,
        maze_generators: Optional[list[Type[BaseMazeGenerator]]] = None,
    ) -> None:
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
        for generator in self.maze_generators:
            if not generator.is_valid_for_config(self.config):
                continue
            return generator
        return None

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        generator = self._get_valid_maze_generator()
        if not generator:
            raise MazeGeneratorError(
                "failed to find a fitting generator for the given config"
            )
        maze_generator = generator(self.config)
        self.grid = maze_generator.grid
        return maze_generator.get_maze_generator()

    def generate_maze(self) -> Maze:
        generator = self._get_valid_maze_generator()
        if not generator:
            raise MazeGeneratorError(
                "failed to find a fitting generator for the given config"
            )
        maze_generator = generator(self.config)
        deque(maze_generator.get_maze_generator(), maxlen=0)
        self.grid = maze_generator.grid
        return Maze(maze_generator.grid, maze_generator.config)
