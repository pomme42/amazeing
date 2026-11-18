import sys
from typing import Optional

from src.amazeing import BackTrackingGenerator, Config, Maze, StandardExport
from src.main import get_config

MAZE_GENERATORS = [BackTrackingGenerator]


def get_config_filename() -> Optional[str]:
    if len(sys.argv) != 1:
        config_filename = sys.argv[1]
    else:
        config_filename = None
    return config_filename


def get_maze(config: Config) -> Maze:
    for generator in MAZE_GENERATORS:
        if generator.is_valid_for_config(config):
            maze_generator = generator(config)
            return maze_generator.generate_maze()
    print("failed to find a generator valid for the config", file=sys.stderr)
    exit(1)


def export(maze: Maze) -> None:
    exporter = StandardExport()
    try:
        exporter.export(maze)
    except OSError as e:
        print(f"error while trying to write the output: {e}", file=sys.stderr)
        exit(1)


def main() -> None:
    config = get_config(get_config_filename())
    maze = get_maze(config)
    export(maze)


if __name__ == "__main__":
    main()
