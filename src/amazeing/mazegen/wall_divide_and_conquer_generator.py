import queue
import random
from math import ceil, floor
from typing import Generator, TypeVar

from .direction import ALL_DIRECTIONS, Direction
from .divide_and_conquer_generator import (DivideAndConquerGenerator,
                                           merge_generators)
from .maze import Maze

T = TypeVar("T")
MIN_SIZE = 3


class WallDivideAndConquerGenerator(DivideAndConquerGenerator):
    """
    generates mazes
    with the wall divide and conquer strategy first apply the divide and
    conquer strategy:
    if the current grid has a width or a height bigger than 3:
    splits it in 4 sub-grids (or 2 if only one of them is bigger than 3)
    then apply the same strategy to each one of them
    and destroy 4 or 1 random walls to connect the 4 or 2 sub-grids
    otherwise, it removes all the walls inside of it
    then in the case of the 2x3 and 3x2 it puts a wall in the middle
    and in the case of the 3x3 it puts 2 random walls in the middle

    then it takes all the possible walls, shuffles them
    and adds them one by one if they can be added to the maze
    without:
    - creating any deadend
    - separating two cells that were next to each other
        by a distance bigger than 3
    """

    def dumb_add_walls(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        walls = []
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                for direction in ALL_DIRECTIONS:
                    walls.append(((x, y), direction))
        random.shuffle(walls)
        for wall in walls:
            (x, y), direction = wall
            if self.grid[y][x].bit_count() >= 2:
                continue
            if not self.is_direction_available((x, y), direction):
                continue
            if self.grid[y + direction[1]][x + direction[0]].bit_count() >= 2:
                continue
            self._open_wall(*wall)
            is_there_path = self.is_there_path(
                Maze(self.grid, self.config),
                (x, y),
                self.get_pos_from_direction((x, y), direction),
                max_cost=3,
            )
            if not is_there_path:
                self._open_wall(*wall)
                continue
            yield wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        """
        suplements the self.dumb_add_walls, to the divide and conquer strategy
        generates a maze and yields the walls one by one
        just after having destroyed them or created them
        """
        return merge_generators(
            super().get_maze_generator(), self.dumb_add_walls()
        )

    def is_there_path(
        self,
        maze: Maze,
        start: tuple[int, int],
        end: tuple[int, int],
        max_cost: int,
    ) -> bool:
        """
        takes a maze, two positions (x, y) and a max cost
        and finds if between those two points there is a path
        of at most max_cost cost using a meet in the middle version of bfs
        so as to be as efficient as possible
        returns True if such a path exist, False otherwise
        """
        start_visited_squares: set[tuple[int, int]] = set()
        end_visited_squares: set[tuple[int, int]] = set()
        q: queue.Queue[tuple[tuple[int, int], int]] = queue.Queue()
        q.put((start, 0))
        costs: dict[tuple[int, int], int] = {}
        while not q.empty():
            current_node, cost = q.get()
            for neighbor in maze.get_neighbors(current_node):
                if neighbor in start_visited_squares:
                    continue
                start_visited_squares.add(neighbor)
                if cost + 1 > floor(max_cost / 2):
                    continue
                costs[neighbor] = cost + 1
                q.put((neighbor, cost + 1))
        q.put((end, 0))
        while not q.empty():
            current_node, cost = q.get()
            for neighbor in maze.get_neighbors(current_node):
                if neighbor in end_visited_squares:
                    continue
                end_visited_squares.add(neighbor)
                if neighbor in start_visited_squares:
                    return True
                if cost + 1 > ceil(max_cost / 2):
                    continue
                costs[neighbor] = cost + 1
                q.put((neighbor, cost + 1))
        return False
