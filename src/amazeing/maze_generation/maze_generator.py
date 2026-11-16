from typing import Protocol

from .. import Config, Maze


class MazeGenerator(Protocol):
    def __init__(self, config: Config) -> None: ...

    def generate_maze(self) -> Maze: ...

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool: ...
