from typing import Any

from pydantic import (BaseModel, Field, ValidationError, field_validator,
                      model_validator)


class Config(BaseModel):
    WIDTH: int = Field(ge=1)
    HEIGHT: int = Field(ge=1)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool = False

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

    def _check_valid_pos(self, pos: tuple[int, int]) -> None:
        x, y = pos
        if x < 0:
            raise ValueError(f"x ({x}) must be bigger than 0")
        if y < 0:
            raise ValueError(f"y ({y}) must be bigger than 0")
        if x >= self.WIDTH:
            raise ValueError(
                f"x ({x}) must be smaller than WIDTH ({self.WIDTH})"
            )
        if y >= self.HEIGHT:
            raise ValueError(
                f"y ({y}) must be smaller than HEIGHT ({self.HEIGHT})"
            )

    @model_validator(mode="after")
    def check_valid_entry_and_exit(self) -> "Config":
        self._check_valid_pos(self.ENTRY)
        self._check_valid_pos(self.EXIT)
        return self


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
