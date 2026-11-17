from typing import Protocol

from ..direction import Direction
from ..maze import Maze


class Solver(Protocol):
    def solve(
        self, maze: Maze, start: tuple[int, int], end: tuple[int, int]
    ) -> list[Direction]: ...
