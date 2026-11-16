import random

from .. import ALL_DIRECTIONS, Cell, Config, Direction, parse_file
from .maze_generator import MazeGenerator


class BackTrackingGenerator(MazeGenerator):
    def __init__(self, config: Config) -> None:
        if not self.is_valid_for_config(config):
            raise ValueError("maze generator not valid for config")
        self.config = config
        self.grid: list[list[Cell]] = []
        self.visited_squares: set[tuple[int, int]] = set()

    @classmethod
    def is_valid_for_config(cls, config: Config) -> bool:
        return True

    def _is_pos_in_grid(self, pos: tuple[int, int]) -> bool:
        x, y = pos
        if x < 0 or y < 0 or x >= self.config.WIDTH or y >= self.config.HEIGHT:
            return False
        return True

    def _get_directions(self) -> list[Direction]:
        directions = [direction for direction in ALL_DIRECTIONS]
        random.shuffle(directions)
        return directions

    def _open_wall(
        self, pos: tuple[int, int], direction: Direction | None
    ) -> None:
        if direction is None:
            return
        if direction == Direction.UP:
            self.grid[pos[1]][pos[0]] ^= Cell.SOUTH_CLOSED
            self.grid[pos[1] + 1][pos[0]] ^= Cell.NORTH_CLOSED
        elif direction == Direction.LEFT:
            self.grid[pos[1]][pos[0]] ^= Cell.EAST_CLOSED
            self.grid[pos[1]][pos[0] + 1] ^= Cell.WEST_CLOSED
        elif direction == Direction.DOWN:
            self.grid[pos[1]][pos[0]] ^= Cell.NORTH_CLOSED
            self.grid[pos[1] - 1][pos[0]] ^= Cell.SOUTH_CLOSED
        elif direction == Direction.RIGHT:
            self.grid[pos[1]][pos[0]] ^= Cell.WEST_CLOSED
            self.grid[pos[1]][pos[0] - 1] ^= Cell.EAST_CLOSED

    def _dfs(
        self,
        pos: tuple[int, int],
        direction: Direction | None,
    ) -> None:
        if pos in self.visited_squares or not self._is_pos_in_grid(pos):
            return
        self.visited_squares.add(pos)
        self._open_wall(pos, direction)
        for direction in self._get_directions():
            x = pos[0] + direction.value[0]
            y = pos[1] + direction.value[1]
            self._dfs((x, y), direction)

    def generate_maze(self) -> list[list[Cell]]:
        self.visited_squares = set()
        self.grid = [
            [Cell.ALL_CLOSED for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)
        ]
        starting_x = random.randint(0, self.config.WIDTH - 1)
        starting_y = random.randint(0, self.config.HEIGHT - 1)
        self._dfs((starting_x, starting_y), None)
        return self.grid


if __name__ == "__main__":
    config = parse_file("config.txt")
    generator = BackTrackingGenerator(config)
    random.seed(67)
    maze = generator.generate_maze()
    print(maze)
