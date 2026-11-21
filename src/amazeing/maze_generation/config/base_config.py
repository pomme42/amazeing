from enum import Enum
from typing import Optional, Protocol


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
    PRIM = "prim"
    KRUSKAL = "kruskal"


class BaseConfig(Protocol):
    """
    model containing the different config settings
    WIDTH: int, must be greater or equal to 1
    HEIGHT: int, must be greater or equal to 1
    ENTRY: (int, int), must be inside the maze
    EXIT: (int, int), must be inside the maze and different than ENTRY
    OUTPUT_FILE: str, file path to which the maze will be exported
    PERFECT: bool, whether the generated maze should be perfect
    SEED: str, a seed making the maze generation deterministic
    INSTANT: bool, whether there should be an animation for
        the maze generation
    ALGORITHM: Algorithm | list[Algorithm]
        (default=list of all algorithms supported)
        algorithm that can be used for the maze generation
        when generating takes the first valid algorithm given the config
    FAST: bool, whether the animation should be fast or slow
        doesn't impact small mazes much
    """

    WIDTH: int
    HEIGHT: int
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    SEED: Optional[str]
    INSTANT: bool
    ALGORITHM: Optional[Algorithm | list[Algorithm]] = None
    FAST: bool

    def regenerate_seed(self) -> None:
        """
        sets the seed as a new random one
        """
        ...

    def get_cells_42(self) -> list[tuple[int, int]]:
        """
        returns the cell the 42 will occupy
        return [] if the maze is too small
        or if one of the cells is occupied by the entry or exit
        """
        ...
