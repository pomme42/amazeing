from typing import Any, Protocol

from ..config import Config
from ..maze_generation import Maze


class ExportError(Exception):
    """
    error that is returned if it fails to export the maze
    """

    pass


class Export(Protocol):
    """
    model for exporters
    has the export method which takes a maze
    and then export it in one way or another depending on the implementation
    """

    def export(self, maze: Maze, config: Config) -> Any:
        """
        takes a maze
        and then export it in one way or another
        depending on the implementation
        """
        ...
