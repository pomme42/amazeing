from enum import IntEnum
from typing import Any


class Cell(IntEnum):
    NORTH_CLOSED = 0b0001
    EAST_CLOSED = 0b0010
    SOUTH_CLOSED = 0b0100
    WEST_CLOSED = 0b1000
    NORTH_EAST_CLOSED = NORTH_CLOSED | EAST_CLOSED
    NORTH_SOUTH_CLOSED = NORTH_CLOSED | SOUTH_CLOSED
    NORTH_WEST_CLOSED = NORTH_CLOSED | WEST_CLOSED
    NORTH_EAST_SOUTH_CLOSED = NORTH_CLOSED | EAST_CLOSED | SOUTH_CLOSED
    NORTH_EAST_WEST_CLOSED = NORTH_CLOSED | EAST_CLOSED | WEST_CLOSED
    NORTH_SOUTH_WEST_CLOSED = NORTH_CLOSED | SOUTH_CLOSED | WEST_CLOSED
    EAST_SOUTH_CLOSED = EAST_CLOSED | SOUTH_CLOSED
    EAST_WEST_CLOSED = EAST_CLOSED | WEST_CLOSED
    EAST_SOUTH_WEST_CLOSED = EAST_CLOSED | SOUTH_CLOSED | WEST_CLOSED
    SOUTH_WEST_CLOSED = SOUTH_CLOSED | WEST_CLOSED
    ALL_CLOSED = 0b1111
    ALL_OPEN = 0b0000

    def __xor__(self, val: Any) -> "Cell":
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) ^ val)

    def __or__(self, val: Any) -> "Cell":
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) ^ val)

    def __and__(self, val: Any) -> "Cell":
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) & val)

    def __str__(self) -> str:
        return hex(self)[2:]
