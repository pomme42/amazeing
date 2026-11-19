from typing import Optional, Protocol

from ..direction import Direction
from ..maze import Maze


class Solver(Protocol):
    def solve(
        self, maze: Maze, start: tuple[int, int], end: tuple[int, int]
    ) -> Optional[list[Direction]]: ...
