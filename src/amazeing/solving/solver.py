from typing import Optional, Protocol

from ..direction import Direction
from ..maze import Maze


class Solver(Protocol):
    """
    model for solvers
    has the solve method which takes a maze and two points (x, y)
    which returns the path found if there is one, None otherwise
    """

    def solve(
        self, maze: Maze, start: tuple[int, int], end: tuple[int, int]
    ) -> Optional[list[Direction]]:
        """
        takes a maze and two positions (x, y)
        returns a list of Direction that if followed from the
        starting position gets to the end position if one was found
        returns None otherwise.
        """
        ...
