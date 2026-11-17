from .. import Maze
from . import Export


class StandardExport(Export):
    def export(self, maze: Maze) -> str:
        result = "\n".join(
            ["".join([hex(cell)[2:] for cell in row]) for row in maze.grid]
        )
        result += "\n\n"
        result += f"{maze.config.ENTRY[0]},{maze.config.ENTRY[1]}\n"
        result += f"{maze.config.EXIT[0]},{maze.config.EXIT[1]}"
        return result
