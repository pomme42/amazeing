import sys
from typing import Optional

from pydantic import ValidationError

from src import Config, Maze, MazeGenerator, StandardExport, parse_file
from src.amazeing.gui.gui import GUI


def get_config(filename: str | None = None) -> Config:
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
    if len(sys.argv) != 1:
        config_filename = sys.argv[1]
    else:
        config_filename = None
    return config_filename


def get_maze(config: Config) -> Maze:
    maze_generator = MazeGenerator(config)
    try:
        return maze_generator.generate_maze()
    except Exception as e:
        print(f"{e}", file=sys.stderr)
        exit(1)


def export(maze: Maze) -> None:
    exporter = StandardExport()
    try:
        exporter.export(maze)
    except OSError as e:
        print(f"error while trying to write the output: {e}", file=sys.stderr)
        exit(1)


def main() -> None:
    try:
        config = get_config()
        maze = get_maze(config)
        export(maze)
        gui = GUI(config)
        gui.make_gui()
    except Exception as e:
        print(e, file=sys.stderr)
        exit(1)


if __name__ == "__main__":
    main()
