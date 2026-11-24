from enum import IntEnum
from typing import Any


class Cell(IntEnum):
    """
    int enum for cells
    the value is a 4 bits number representing the walls of the cell
    if the left wall is present then the first bit (leftmost) is on
    if the bottom wall is present then the second bit is on
    if the right wall is present then the third bit is on
    if the top wall is present then the fourth bit (rightmost) is on
    presence of magic methods to allow
    direction binary operation on the cells (xor, or and and)
    hexadecimal representation when turning the cell into a string
    """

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
        """
        does the binary xor operation between the cell
        and another cell or an int
        """
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) ^ val)

    def __or__(self, val: Any) -> "Cell":
        """
        does the binary or operation between the cell
        and another cell or an int
        """
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) ^ val)

    def __and__(self, val: Any) -> "Cell":
        """
        does the binary and operation between the cell
        and another cell or an int
        """
        if isinstance(val, Cell):
            val = int(val)
        return Cell(int(self) & val)

    def __str__(self) -> str:
        """
        turns the cell into its hexadecimal representation
        """
        return hex(self)[2:]
