import sys

from pydantic import ValidationError

from amazeing import parse_file
from amazeing.config import Config
from amazeing.gui.gui import GUI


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


def main() -> None:
    try:
        gui = GUI(get_config())
        gui.make_gui()
    except Exception as e:
        print(e, file=sys.stderr)
        exit(1)


if __name__ == "__main__":
    main()
