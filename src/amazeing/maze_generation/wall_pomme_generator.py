import queue
import random
from math import ceil, floor
from typing import Generator, Optional, TypeVar

from ..cell import Cell
from ..config import Config
from ..direction import ALL_DIRECTIONS, Direction
from ..maze import Maze
from ..solving.bfs import BFS
from .pomme_generator import PommeGenerator

T = TypeVar("T")
MIN_SIZE = 3


def merge_generators(
    *generators: Generator[T, None, None],
) -> Generator[T, None, None]:
    for generator in generators:
        for value in generator:
            yield value


class WallPommeGenerator(PommeGenerator):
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
            is_there_path = self.WallOptimisedBFS().is_there_path(
                Maze(self.grid, self.config),
                (x, y),
                (x + direction[0], y + direction[1]),
                max_cost=3,
            )
            if not is_there_path:
                self._open_wall(*wall)
                continue
            yield wall

    def get_maze_generator(
        self,
    ) -> Generator[tuple[tuple[int, int], Direction | None], None, None]:
        return merge_generators(
            super().get_maze_generator(), self.dumb_add_walls()
        )

    class WallOptimisedBFS:
        @classmethod
        def is_there_path(
            cls,
            maze: Maze,
            start: tuple[int, int],
            end: tuple[int, int],
            max_cost: int,
        ) -> bool:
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
