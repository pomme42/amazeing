from enum import Enum


class Direction(Enum):
    UP = (0, -1)
    RIGHT = (1, 0)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    def __str__(self) -> str:
        if self == self.UP:
            return "N"
        if self == self.RIGHT:
            return "E"
        if self == self.DOWN:
            return "S"
        if self == self.LEFT:
            return "W"
        return "?"


ALL_DIRECTIONS = [
    Direction.UP,
    Direction.RIGHT,
    Direction.DOWN,
    Direction.LEFT,
]
