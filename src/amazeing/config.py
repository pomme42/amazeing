import random
import sys
from enum import Enum
from functools import cache
from typing import Any, Optional

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    field_validator,
    model_validator,
)


def generate_seed() -> str:
    return "".join(random.choices("0123456789", k=20))


@cache
def get_cells_42_helper(width: int, height: int) -> list[tuple[int, int]]:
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
    HUNTKILL = "huntkill"
    BACKTRACKING = "backtracking"
    POMME = "pomme"
    WALLPOMME = "wallpomme"


class Config(BaseModel):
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
        if type(data) is str and "," in data:
            return map(lambda x: x.strip().lower(), data.split(","))
        elif type(data) is str:
            return data.strip().lower()
        return data

    @field_validator("ENTRY", "EXIT", mode="before")
    @classmethod
    def check_entry(cls, data: Any) -> Any:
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
        if self.ENTRY == self.EXIT:
            raise ValueError("entry and exit cannot be the same")
        return self

    def _check_valid_pos(self, pos: tuple[int, int], name: str) -> None:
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
        self._check_valid_pos(self.ENTRY, "ENTRY")
        self._check_valid_pos(self.EXIT, "EXIT")
        self.warning_missing_42()
        return self

    def regenerate_seed(self) -> None:
        self.SEED = generate_seed()

    def warning_missing_42(self) -> None:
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
        return get_cells_42_helper(self.WIDTH, self.HEIGHT)

    def is_entry_in_42(self) -> bool:
        return self.ENTRY in self.__get_cells_42()

    def is_exit_in_42(self) -> bool:
        return self.EXIT in self.__get_cells_42()

    def is_grid_too_small_for_42(self) -> bool:
        return self.WIDTH < 10 or self.HEIGHT < 7

    def get_cells_42(self) -> list[tuple[int, int]]:
        if self.is_grid_too_small_for_42():
            return []
        cells = self.__get_cells_42()
        if self.ENTRY in cells or self.EXIT in cells:
            return []
        return cells


def parse_file(file_name: str) -> Config:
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


if __name__ == "__main__":
    try:
        print(parse_file("config.txt"))
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])
