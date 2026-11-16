from . import Cell, Config


class Maze:
    def __init__(self, maze: list[list[Cell]], config: Config) -> None:
        self.maze = maze
        self.config = config
