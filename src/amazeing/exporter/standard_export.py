from ..maze import Maze
from ..solving.bfs import BFS
from .export import Export, ExportError


class StandardExport(Export):
    """
    export the maze in a file with the following format:
    maze, one line per row, each cell being represented in
    hexadecimal with 4 bits each
    (leftmost bit being on if there is a wall on the left)
    (second bit being on if there is a wall on the bottom)
    (third bit being on if there is a wall on the right)
    (rightmost bit being on if there is a wall on the top)
    then a new line
    then the entry position as x,y
    then the exit position as x,y
    then the path from the entry to the exit
    W meaning west, so going left
    S meaning south, so going down
    E meaning west, so going right
    N meaning west, so going up
    """

    def export(self, maze: Maze) -> None:
        """
        takes a maze
        exports it in maze.config.OUTPUT_FILE with the following format:
        maze, one line per row, each cell being represented in
        hexadecimal with 4 bits each
        (leftmost bit being on if there is a wall on the left)
        (second bit being on if there is a wall on the bottom)
        (third bit being on if there is a wall on the right)
        (rightmost bit being on if there is a wall on the top)
        then a new line
        then the entry position as x,y
        then the exit position as x,y
        then the shortest path from the entry to the exit (uses bfs)
        W meaning west, so going left
        S meaning south, so going down
        E meaning west, so going right
        N meaning west, so going up

        returns nothing
        raises an ExportError if it fails to find a path between
        the entry and exit
        raises an OSError if it fails to write to the file
        """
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
