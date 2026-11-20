from typing import Any, Protocol

from ..maze import Maze


class Export(Protocol):
    def export(self, maze: Maze) -> Any: ...
