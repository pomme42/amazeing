from typing import Protocol

from .. import Cell, Config


class MazeGenerator(Protocol):
    def __init__(self, config: Config) -> None: ...

    def generate_maze(self) -> list[list[Cell]]: ...

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool: ...
