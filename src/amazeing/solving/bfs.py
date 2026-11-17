import queue

from .. import Cell, Config, Direction


class BFS:
    def solve(self, maze: list[list[Cell]], config: Config) -> list[Direction]:
        q: queue.Queue[tuple[tuple[int, int], int]] = queue.Queue()
        q.put((config.ENTRY, 0))
        costs: dict[tuple[int, int], int] = {}
        while not q.empty():
            (x, y), cost = q.get()
            if (x, y) in costs and costs[(x, y)] <= cost:
                continue
            costs[(x, y)] = cost
            # for neighbor in maze.get_neighbors()
        return []
