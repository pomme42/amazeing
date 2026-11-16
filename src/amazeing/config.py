from typing import Any

from pydantic import BaseModel, Field, field_validator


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
    print(parse_file("config.txt"))
