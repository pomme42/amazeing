from enum import Enum
from typing import Generator


class Direction(Enum):
    """
    enum for directions
    UP, RIGHT, DOWN, LEFT
    each of them has as a value a tuple (x, y) that if added to a position
    (pos[0] + direction[0], pos[1] + direction[1])
    gets the position after going that direction once
    if turned into a string will give:
    UP -> N
    RIGHT -> E
    DOWN -> S
    LEFT -> W
    """

    UP = (0, -1)
    RIGHT = (1, 0)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    def __str__(self) -> str:
        """
        takes itself
        returns a string:
        UP -> "N"
        RIGHT -> "E"
        DOWN -> "S"
        LEFT -> "W"
        """
        if self == self.UP:
            return "N"
        if self == self.RIGHT:
            return "E"
        if self == self.DOWN:
            return "S"
        if self == self.LEFT:
            return "W"
        return "?"

    def __getitem__(self, index: int) -> int:
        """
        allows direct indexing of Direction
        instead of having to use .value
        """
        if self == self.UP:
            return (0, -1)[index]
        if self == self.RIGHT:
            return (1, 0)[index]
        if self == self.DOWN:
            return (0, 1)[index]
        if self == self.LEFT:
            return (-1, 0)[index]
        return 0

    def __iter__(self) -> Generator[int, None, None]:
        """
        allows iterating over direction,
        can be useful for the following expression:
        x, y = direction
        """
        yield self[0]
        yield self[1]


ALL_DIRECTIONS = [
    Direction.UP,
    Direction.RIGHT,
    Direction.DOWN,
    Direction.LEFT,
]
