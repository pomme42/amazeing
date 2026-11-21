import random
import sys
from enum import Enum
from functools import cache
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator, model_validator


def generate_seed() -> str:
    """
    returns a seed as a string of 20 random digits
    """
    return "".join(random.choices("0123456789", k=20))


@cache
def get_cells_42_helper(width: int, height: int) -> list[tuple[int, int]]:
    """
    takes the dimension of the grid
    and returns the expected position of the 42 cells
    doesn't check if there should be a 42
    """
    x = (width - 1) // 2
    y = (height - 1) // 2
    return [
        (x - 1, y),
        (x - 2, y),
        (x - 3, y),
        (x + 1, y),
        (x + 2, y),
        (x + 3, y),
        (x - 1, y + 1),
        (x - 1, y + 2),
        (x - 3, y - 1),
        (x - 3, y - 2),
        (x + 1, y + 1),
        (x + 1, y + 2),
        (x + 2, y + 2),
        (x + 3, y + 2),
        (x + 3, y - 1),
        (x + 1, y - 2),
        (x + 2, y - 2),
        (x + 3, y - 2),
    ]


class Algorithm(Enum):
    """
    enum of the different algorithms
    - huntkill
    - backtracking
    - pomme
    - wallpomme
    """

    HUNTKILL = "huntkill"
    BACKTRACKING = "backtracking"
    POMME = "pomme"
    WALLPOMME = "wallpomme"


class Config(BaseModel):
    """
    pydantic model containing the different config settings for the config file
    WIDTH: int, must be greater or equal to 1
    HEIGHT: int, must be greater or equal to 1
    ENTRY: (int, int), must be inside the maze
    EXIT: (int, int), must be inside the maze and different than ENTRY
    OUTPUT_FILE: str, file path to which the maze will be exported
    PERFECT: bool (default=False), whether the generated maze should be perfect
    SEED: str (default=random), a seed making the maze generation deterministic
    INSTANT: bool (default False), whether there should be an animation for
        the maze generation
    ALGORITHM: Algorithm | list[Algorithm]
        (default=list of all algorithms supported)
        algorithm that can be used for the maze generation
        when generating takes the first valid algorithm given the config
    FAST: bool (default=False), whether the animation should be fast or slow
        doesn't impact small mazes much
    """

    WIDTH: int = Field(ge=1)
    HEIGHT: int = Field(ge=1)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool = False
    SEED: Optional[str] = generate_seed()
    INSTANT: bool = False
    ALGORITHM: Optional[Algorithm | list[Algorithm]] = None
    FAST: bool = False

    @field_validator("ALGORITHM", mode="before")
    @classmethod
    def check_algorithm(cls, data: Any) -> Any:
        """
        ensure more freedom in list notation
        (e.g. ALGORITHM = huntkill, backtracking, wallpomme, pomme)
        """
        if type(data) is str and "," in data:
            return map(lambda x: x.strip().lower(), data.split(","))
        elif type(data) is str:
            return data.strip().lower()
        return data

    @field_validator("ENTRY", "EXIT", mode="before")
    @classmethod
    def check_entry(cls, data: Any) -> Any:
        """
        check whether the position is correctly formed
        x, y
        where both x and y are int
        applies to both entry and exit
        """
        if not isinstance(data, str):
            return data
        if data.count(",") != 1:
            raise ValueError("position is not valid must be x,y")
        x, y = data.split(",")
        try:
            return (int(x), int(y))
        except Exception:
            raise ValueError("position is not valid must be x,y")

    @model_validator(mode="after")
    def check_entry_exit_diff(self) -> "Config":
        """
        ensures entry and exit are not the same
        """
        if self.ENTRY == self.EXIT:
            raise ValueError("entry and exit cannot be the same")
        return self

    def _check_valid_pos(self, pos: tuple[int, int], name: str) -> None:
        """
        takes the position (x, y) and the name (entry or exit)
        verifies whether the position fits inside the dimension of the grid
        raises an ValueError if not, using the name to improve the message
        """
        x, y = pos
        if x < 0:
            raise ValueError(f"{name}, x ({x}) must be bigger than 0")
        if y < 0:
            raise ValueError(f"{name}, y ({y}) must be bigger than 0")
        if x >= self.WIDTH:
            raise ValueError(
                f"{name}, x ({x}) must be smaller than WIDTH ({self.WIDTH})"
            )
        if y >= self.HEIGHT:
            raise ValueError(
                f"{name}, y ({y}) must be smaller than HEIGHT ({self.HEIGHT})"
            )

    @model_validator(mode="after")
    def check_valid_entry_and_exit(self) -> "Config":
        """
        verifies whether the positions of entry and exit fit inside
        the dimension of the grid
        raising a ValueError if not
        also prints a warning on stderr if the 42 is not gonna be part
        of the maze
        """
        self._check_valid_pos(self.ENTRY, "ENTRY")
        self._check_valid_pos(self.EXIT, "EXIT")
        self.warning_missing_42()
        return self

    def regenerate_seed(self) -> None:
        """
        sets the seed as a new random one
        """
        self.SEED = generate_seed()

    def warning_missing_42(self) -> None:
        """
        checks if there is gonna be a 42 in the maze
        and warn on stderr if there isn't
        cases in which there isn't:
        - maze too small
        - entry or exit on one of the cell the 42 should have occupied
        """
        if self.is_grid_too_small_for_42():
            print(
                "didn't put the 42 because grid too small",
                file=sys.stderr,
            )
        elif self.is_entry_in_42():
            print(
                "didn't put the 42 because of the entry position",
                file=sys.stderr,
            )
        elif self.is_exit_in_42():
            print(
                "didn't put the 42 because of the exit position",
                file=sys.stderr,
            )

    def __get_cells_42(self) -> list[tuple[int, int]]:
        """
        returns the list of the cells
        that are part of the 42 assuming they should be present
        """
        return get_cells_42_helper(self.WIDTH, self.HEIGHT)

    def is_entry_in_42(self) -> bool:
        """
        check whether the entry is on one of the cells
        the 42 should occupied return True if such
        False otherwise
        """
        return self.ENTRY in self.__get_cells_42()

    def is_exit_in_42(self) -> bool:
        """
        check whether the exit is on one of the cells
        the 42 should occupied return True if such
        False otherwise
        """
        return self.EXIT in self.__get_cells_42()

    def is_grid_too_small_for_42(self) -> bool:
        """
        returns True if the maze is too small for the 42 False otherwise
        """
        return self.WIDTH < 10 or self.HEIGHT < 7

    def get_cells_42(self) -> list[tuple[int, int]]:
        """
        returns the cell the 42 will occupy
        return [] if the maze is too small
        or if one of the cells is occupied by the entry or exit
        """
        if self.is_grid_too_small_for_42():
            return []
        cells = self.__get_cells_42()
        if self.ENTRY in cells or self.EXIT in cells:
            return []
        return cells


def parse_file(file_name: str) -> Config:
    """
    takes a file_name
    tries to open the file, read the content
    and parse it into a Config
    that it will then return
    raises an SyntaxError if one of the line is not valid
    raises an OSError if it fails to open or read the file
    raises a ValidationError if one of the fields is not valid
    """
    with open(file_name, "r", encoding="utf8") as f:
        file_content = f.read()
    settings = {}
    for line in file_content.split("\n"):
        if line.startswith("#") or not line:
            continue
        if "=" not in line:
            raise SyntaxError(
                f"Error - line must contain an equal sign: '{line}'"
            )
        settings[line.split("=")[0].strip()] = "=".join(
            line.split("=")[1:]
        ).strip()
    return Config.model_validate(settings)
