import queue
from typing import Optional

from ..direction import Direction
from ..maze import Maze
from .solver import Solver


class BFS(Solver):
    """
    uses the bfs strategy to find the shortest path between two points
    """

    @classmethod
    def _get_direction_list_from_direction_set(
        cls,
        maze: Maze,
        previous_node: dict[tuple[int, int], tuple[int, int]],
        start: tuple[int, int],
        end: tuple[int, int],
    ) -> Optional[list[Direction]]:
        """
        takes a maze, a starting point, an ending point
        and a dictionary for which the key like the value is a position (x, y)
        it then returns the path from start to end as a list of direction
        assumes that there is a valid path except if the value for the key end
        is None
        """
        if previous_node.get(end) is None:
            return None
        directions: list[Direction] = []
        current_pos = end
        while current_pos != start:
            directions.append(
                maze.get_directions_from_nodes(
                    current_pos, previous_node[current_pos]
                )
            )
            current_pos = previous_node[current_pos]
        return directions[::-1]

    @classmethod
    def solve(
        cls, maze: Maze, start: tuple[int, int], end: tuple[int, int]
    ) -> Optional[list[Direction]]:
        """
        takes a maze and two positions (x, y)
        returns a list of Direction that if followed from the
        starting position gets to the end position if one was found
        returns None otherwise.
        """
        q: queue.Queue[tuple[tuple[int, int], int]] = queue.Queue()
        q.put((start, 0))
        costs: dict[tuple[int, int], int] = {}
        previous_node: dict[tuple[int, int], tuple[int, int]] = {}
        while not q.empty():
            current_node, cost = q.get()
            for neighbor in maze.get_neighbors(current_node):
                if neighbor in costs and costs[neighbor] <= cost + 1:
                    continue
                costs[neighbor] = cost
                previous_node[neighbor] = current_node
                q.put((neighbor, cost + 1))
        maze.path = cls._get_direction_list_from_direction_set(
            maze, previous_node, start, end
        )
        return maze.path
