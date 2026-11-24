import sys
from typing import Optional

from pydantic import ValidationError

from src.amazeing import (Config, Maze, MazeGenerator, StandardExport,
                          parse_file)
from src.amazeing.gui.gui import GUI


def get_config(filename: str | None = None) -> Config:
    """
    takes an optional filename (default = "config.txt")
    and tries to open it, read it and parse it
    if it fails ir prints the error message on the stderr
    and exit with a status code of 1
    """
    try:
        return parse_file(filename or "config.txt")
    except ValidationError as e:
        print("failed to validate config:", file=sys.stderr)
        for error in e.errors():
            print(error["msg"], file=sys.stderr)
        exit(1)
    except (OSError, SyntaxError) as e:
        print(f"error while trying to read the config: {e}", file=sys.stderr)
        exit(1)


def get_config_filename() -> Optional[str]:
    """
    reads the argv and returns the first argument if there is one
    None otherwise
    """
    if len(sys.argv) != 1:
        config_filename = sys.argv[1]
    else:
        config_filename = None
    return config_filename


def get_maze(config: Config) -> Maze:
    """
    takes a config
    returns a maze generated with the config
    if it fails it prints the error message on the stderr
    and exit with a status code of 1
    """
    maze_generator = MazeGenerator(config)
    try:
        return maze_generator.generate_maze()
    except Exception as e:
        print(f"{e}", file=sys.stderr)
        exit(1)


def export(maze: Maze, config: Config) -> None:
    """
    takes a maze
    exports it into a file
    if it fails it prints the error message on the stderr
    and exit with a status code of 1
    """
    exporter = StandardExport()
    try:
        exporter.export(maze, config)
    except OSError as e:
        print(f"error while trying to write the output: {e}", file=sys.stderr)
        exit(1)


def main() -> None:
    """
    tries to read the config file,
    generate the maze from it
    export it into a file
    then use it for the gui visualisation
    if an Exception occurs at any point
    it catches, prints it on the stderr
    and exit with a status code of 1
    """
    try:
        config = get_config()
        maze = get_maze(config)
        export(maze, config)
        gui = GUI(config)
        gui.make_gui()
    except Exception as e:
        print(e, file=sys.stderr)
        exit(1)


if __name__ == "__main__":
    main()
