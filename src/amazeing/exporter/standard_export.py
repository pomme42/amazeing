from ..maze import Maze
from ..solving.bfs import BFS
from .export import Export


class ExportError(Exception):
    pass


class StandardExport(Export):
    def export(self, maze: Maze) -> None:
        if not maze.path:
            path = BFS().solve(maze, maze.config.ENTRY, maze.config.EXIT)
            if not path:
                raise ExportError("failed to find a path to the maze")
        else:
            path = maze.path
        result = "\n".join(
            ["".join([hex(cell)[2:] for cell in row]) for row in maze.grid]
        )
        result += "\n\n"
        result += f"{maze.config.ENTRY[0]},{maze.config.ENTRY[1]}\n"
        result += f"{maze.config.EXIT[0]},{maze.config.EXIT[1]}\n"
        result += "".join(map(str, path)) + "\n"
        with open(maze.config.OUTPUT_FILE, "w", encoding="utf8") as f:
            f.write(result)
