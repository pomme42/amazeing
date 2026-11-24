import random
from typing import Generator, Optional, TypeVar

from .base_maze_generator import BaseMazeGenerator
from .cell import Cell
from .config.base_config import BaseConfig as Config
from .direction import ALL_DIRECTIONS, Direction

T = TypeVar("T")
MIN_SIZE = 3


def merge_generators(
    *generators: Generator[T, None, None],
) -> Generator[T, None, None]:
    """
    merge generators together
    by consuming the first one
    then the others in order
    and yielding each time the result
    """
    for generator in generators:
        for value in generator:
            yield value


class DivideAndConquerGenerator(BaseMazeGenerator):
    """
    generates mazes
    with the following strategy:
    if the current grid has a width or a height bigger than 3:
    splits it in 4 sub-grids (or 2 if only one of them is bigger than 3)
    then apply the same strategy to each one of them
    and destroy 4 or 1 random walls to connect the 4 or 2 sub-grids
    otherwise, it removes all the walls inside of it
    then in the case of the 2x3 and 3x2 it puts a wall in the middle
    and in the case of the 3x3 it puts 2 random walls in the middle
    """

    def __init__(self, config: Config) -> None:
        """
        initialises the generator
        sets the config
        sets the grid as fully filled with walls
        raises an ValueError if the config is not valid for this generator
        """
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(config.WIDTH)]
            for _ in range(config.HEIGHT)
        ]

    def _is_wall_valid_for_destruction(
        self, wall: tuple[tuple[int, int], Direction]
    ) -> bool:
        """
        check whether the wall is valid for destruction
        condition in which the wall is not valid for destruction:
        - the wall is part of the 42 pattern
        - the wall doesn't exit
        - the wall is part of the extern border
        """
        pos, direction = wall
        if pos in self.config.get_cells_42():
            return False
        if (
            self.get_pos_from_direction(pos, direction)
        ) in self.config.get_cells_42():
            return False
        if self.is_direction_available(pos, direction):
            return False
        if pos[0] == 0 and direction == Direction.LEFT:
            return False
        if pos[0] == self.config.WIDTH - 1 and direction == Direction.RIGHT:
            return False
        if pos[1] == 0 and direction == Direction.UP:
            return False
        if pos[1] == self.config.HEIGHT - 1 and direction == Direction.DOWN:
            return False
        return True

    def empty_square(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then removes all the walls inside it
        doesn't remove the extern border
        yield the walls one by one
        each time just after removing it
        """
        walls: list[tuple[tuple[int, int], Direction]] = []
        for x in range(left, right):
            for y in range(top, bottom):
                walls.append(((x, y), Direction.RIGHT))
                walls.append(((x, y), Direction.DOWN))
        for x in range(left, right):
            walls.append(((x, bottom), Direction.RIGHT))
        for y in range(top, bottom):
            walls.append(((right, y), Direction.DOWN))
        for wall in filter(self._is_wall_valid_for_destruction, walls):
            self._open_wall(wall[0], wall[1])
            yield wall

    def three_three_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then puts 2 random walls inside of it
        both of them are part of the cell in the center of the sub-grid
        yield the walls one by one
        each time just after creating it
        the subgrid is assumed to be empty (self.empty_square)
        and of dimension 3x3
        """
        x = (right + left) // 2
        y = (bottom + top) // 2
        directions = random.sample(ALL_DIRECTIONS, k=2)
        walls = map(lambda direction: ((x, y), direction), directions)
        for wall in walls:
            self._open_wall(wall[0], wall[1])
            yield wall

    def two_three_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then puts 1 random wall inside of it at the center
        yield the wall after creating it
        the subgrid is assumed to be empty (self.empty_square)
        and of dimension 2x3
        """
        x = (left + right) // 2
        y = top
        wall = ((x, y), Direction.DOWN)
        self._open_wall(*wall)
        yield wall

    def three_two_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then puts 1 random wall inside of it at the center
        yield the wall after creating it
        the subgrid is assumed to be empty (self.empty_square)
        and of dimension 3x2
        """
        x = left
        y = (bottom + top) // 2
        wall = ((x, y), Direction.RIGHT)
        self._open_wall(*wall)
        yield wall

    def does_subsquare_contains_42(
        self, top: int, bottom: int, left: int, right: int
    ) -> bool:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        and checks whether at least one of the cells inside it
        is part of the 42 pattern at the center of the maze
        """
        cells_42 = self.config.get_cells_42()
        for x in range(left, right + 1):
            for y in range(top, bottom + 1):
                if (x, y) in cells_42:
                    return True
        return False

    def _generate_little_subgrid_maze(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then makes it empty using self.empty_square
        and based on the size of the subgrid puts 0 to 2 walls
        inside of it in a way that makes it guaranteed
        that the subgrid has no dead end (except if 42 pattern)
        yields the walls one by one each time just after destroying them
        assumes the grid is either of size 3x3, 2x3, 3x2 or 2x2
        """
        generators = [self.empty_square(top, bottom, left, right)]
        if self.does_subsquare_contains_42(top, bottom, left, right):
            pass
        elif bottom - top == 2 and right - left == 2:
            generators.append(
                self.three_three_generator(top, bottom, left, right)
            )
        elif bottom - top == 2 and right - left == 1:
            generators.append(
                self.three_two_generator(top, bottom, left, right)
            )
        elif bottom - top == 1 and right - left == 2:
            generators.append(
                self.two_three_generator(top, bottom, left, right)
            )
        return merge_generators(*generators)

    def get_wall_range(
        self,
        top: int,
        bottom: int,
        left: int,
        right: int,
        direction: Direction,
    ) -> list[tuple[tuple[int, int], Direction]]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        and a direction
        then returns a list of walls
        corresponding to all the cells included in the sub-grid
        with the given direction
        and filters them to only returns those that are valid for destruction
        (self._is_wall_valid_for_destruction)
        """
        walls = []
        for y in range(top, bottom + 1):
            for x in range(left, right + 1):
                walls.append(((x, y), direction))
        return list(filter(self._is_wall_valid_for_destruction, walls))

    def get_random_wall_in_range(
        self,
        top: int,
        bottom: int,
        left: int,
        right: int,
        direction: Direction,
    ) -> Optional[tuple[tuple[int, int], Direction]]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        and a direction
        then returns a wall
        which corresponds to a random cell in the subgrid
        and the given direction
        filters the (cells, direction)
        where the wall would not be valid for destruction
        (self._is_wall_valid_for_destruction)
        """
        walls = self.get_wall_range(top, bottom, left, right, direction)
        if not walls:
            return None
        return random.choice(walls)

    def merge_mazes(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then merge the mazes of the sub-grids
        generated by self._generate_little_subgrid_maze
        by choosing a random valid wall
        in each subgrid's connection inside the whole sub-grid if it finds one
        yields the walls destroyed this way one by one
        each time after destroying it
        assumes that the subgrids have already been turned into valid mazes
        """
        walls: list[Optional[tuple[tuple[int, int], Direction]]] = []
        if bottom - top >= MIN_SIZE and right - left >= MIN_SIZE:
            # right wall of top left square
            x = (left + right) // 2
            wall = self.get_random_wall_in_range(
                top, (top + bottom) // 2, x, x, Direction.RIGHT
            )
            walls.append(wall)
            # bottom wall of top left square
            y = (top + bottom) // 2
            wall = self.get_random_wall_in_range(
                y, y, left, (left + right) // 2, Direction.DOWN
            )
            walls.append(wall)
            # left wall of bottom right square
            x = (left + right) // 2 + 1
            wall = self.get_random_wall_in_range(
                (top + bottom) // 2 + 1, bottom, x, x, Direction.LEFT
            )
            walls.append(wall)
            # top wall of bottom right square
            y = (top + bottom) // 2 + 1
            wall = self.get_random_wall_in_range(
                y, y, (left + right) // 2 + 1, right, Direction.UP
            )
            walls.append(wall)
        elif bottom - top >= MIN_SIZE:
            # bottom wall of top square
            y = (top + bottom) // 2
            wall = self.get_random_wall_in_range(
                y, y, left, right, Direction.DOWN
            )
            walls.append(wall)
        elif right - left >= MIN_SIZE:
            # right wall of left square
            x = (left + right) // 2
            wall = self.get_random_wall_in_range(
                top, bottom, x, x, Direction.RIGHT
            )
            walls.append(wall)
        for wall in walls:
            if wall:
                self._open_wall(*wall)
                yield wall

    def _get_maze_generator(
        self, top: int, bottom: int, left: int, right: int
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        takes the coordinates of a sub-grid
        going from top to bottom (including)
        and from left to right (including)
        then recursively splits it in 4 subgrids
        (or 2 if only one of them is bigger than 3)
        until the sub-grid is smaller or of the size of a 3x3
        then it applies a simple strategy (self._generate_little_subgrid_maze)
        to assure it is a valid maze
        once the sub-grids have been turned into mazes
        it connects them so has to guarante no dead-ends (except if 42 pattern)
        nor 3x3 empty zones
        and that every zone is reachable from each other (self.merge_mazes)
        it yields the walls one by one each time after destroying
        """
        if bottom - top >= MIN_SIZE and right - left >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    left,
                    ((left + right) // 2),
                ),
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    ((left + right) // 2) + 1,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    ((left + right) // 2) + 1,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    left,
                    ((left + right) // 2),
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        elif bottom - top >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    ((top + bottom) // 2),
                    left,
                    right,
                ),
                self._get_maze_generator(
                    ((top + bottom) // 2) + 1,
                    bottom,
                    left,
                    right,
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        elif right - left >= MIN_SIZE:
            return merge_generators(
                self._get_maze_generator(
                    top,
                    bottom,
                    left,
                    ((left + right) // 2) + 1,
                ),
                self._get_maze_generator(
                    top,
                    bottom,
                    ((left + right) // 2),
                    right,
                ),
                self.merge_mazes(top, bottom, left, right),
            )
        return self._generate_little_subgrid_maze(top, bottom, left, right)

    def dumb_remove_deadends(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        goes through every cell and check whether it's a dead-end
        (if the cell has 3 walls)
        if it is the case then
        it tries to find a wall that can be destroyed
        (self._is_wall_valid_for_destruction(wall))
        and if it finds one, it destroys it
        it yields the wall after destroying it
        """
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell.bit_count() < 3:
                    continue
                for direction in ALL_DIRECTIONS:
                    wall = ((x, y), direction)
                    if (
                        self._is_wall_valid_for_destruction(wall)
                        and cell.bit_count() >= 3
                    ):
                        self._open_wall(*wall)
                        yield wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        apply the divide and conquer strategy:
        if the current grid has a width or a height bigger than 3:
        splits it in 4 sub-grids (or 2 if only one of them is bigger than 3)
        then apply the same strategy to each one of them
        and destroy 4 or 1 random walls to connect the 4 or 2 sub-grids
        otherwise, it removes all the walls inside of it
        then in the case of the 2x3 and 3x2 it puts a wall in the middle
        and in the case of the 3x3 it puts 2 random walls in the middle
        yielding each time the wall that it destroyed after having done so
        """
        random.seed(self.config.SEED)
        base_maze_generator = self._get_maze_generator(
            0,
            self.config.HEIGHT - 1,
            0,
            self.config.WIDTH - 1,
        )
        return merge_generators(
            base_maze_generator, self.dumb_remove_deadends()
        )

    @classmethod
    def is_valid_for_config(self, config: Config) -> bool:
        """
        check whether the divide and conquer strategy is valid given the config
        returns False if the PEFECT setting is set to true
        false otherwise
        """
        return not config.PERFECT
