from typing import Generator, Protocol

from .. import Config, Direction, Maze


class MazeGenerator(Protocol):
    def __init__(self, config: Config) -> None: ...

    def generate_maze(self) -> Maze: ...

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]: ...

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool: ...
