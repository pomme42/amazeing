from mlx import Mlx
from amazeing import Cell
from typing import Any
from amazeing.maze_generation import BackTrackingGenerator
from typing import Generator
from amazeing import ALL_DIRECTIONS, Config, Direction, Maze

colorn = (0xFF, 0x00, 0x00, 0xFF)
colors = (0xFF, 0x00, 0x00, 0xFF)
colorw = (0xFF, 0x00, 0x00, 0xFF)
colore = (0xFF, 0x00, 0x00, 0xFF)


WIDTH = 2000
HEIGHT = 2000
thickness = 3
# maze = [
#     [0b1111, 0b1111, 0b1111, 0b1111],
#     [0b1111, 0b1111, 0b1111, 0b1111],
#     [0b1111, 0b1111, 0b1111, 0b1111],
#     [0b1111, 0b1111, 0b1111, 0b1111],
#     [0b1111, 0b1111, 0b1111, 0b1111],
# ]


class BTGnGen:
    def __init__(
        self,
        btg: BackTrackingGenerator,
        gen: Generator[tuple[tuple[int, int], Direction | None], None, None],
    ):
        self.btg = btg
        self.gen = gen


class GUI:
    def __init__(self, width: int, height: int) -> None:
        self.wall_width, self.wall_length = self.get_maze_size(width, height)
        self.m, self.mlx_ptr, self.win_ptr, self.img_ptr, self.data = (
            self.init_mlx()
        )

    @classmethod
    def get_maze_size(cls, width, height) -> tuple[int, int]:
        width_wall = WIDTH // width
        height_wall = HEIGHT // height
        return (width_wall, height_wall)

    @classmethod
    def init_mlx(cls) -> tuple[Mlx, Any, Any, Any, memoryview]:
        m = Mlx()

        mlx_ptr = m.mlx_init()
        win_ptr = m.mlx_new_window(mlx_ptr, WIDTH, HEIGHT, "Game loop")
        img_ptr = m.mlx_new_image(mlx_ptr, WIDTH, HEIGHT)
        data = m.mlx_get_data_addr(img_ptr)[0]
        return (m, mlx_ptr, win_ptr, img_ptr, data)

    def print_north_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for curr_line in range(thickness):
            for offset in range(
                (
                    curr_line * WIDTH
                    + curr_row * self.wall_length * WIDTH
                    + curr_cell * self.wall_width
                )
                * 4,
                (
                    curr_line * WIDTH
                    + curr_row * self.wall_length * WIDTH
                    + curr_cell * self.wall_width
                    + self.wall_width
                )
                * 4,
                4,
            ):
                for i in range(4):
                    self.data[offset + i] = colorn[i]

    def print_south_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for curr_line in range(1, thickness + 1):
            for offset in range(
                (
                    curr_line * WIDTH * -1
                    + (curr_row + 1) * self.wall_length * WIDTH
                    + curr_cell * self.wall_width
                )
                * 4,
                (
                    curr_line * WIDTH * -1
                    + (curr_row + 1) * self.wall_length * WIDTH
                    + curr_cell * self.wall_width
                    + self.wall_width
                )
                * 4,
                4,
            ):
                for i in range(4):
                    self.data[offset + i] = colors[i]

    def print_west_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for height in range(
            (curr_row * self.wall_length),
            (curr_row * self.wall_length + self.wall_length),
        ):
            for curr_line in range(0, thickness * 4, 4):
                for i in range(4):
                    self.data[
                        height * WIDTH * 4
                        + curr_cell * self.wall_width * 4
                        + i
                        + curr_line
                    ] = colorw[i]

    def print_east_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for height in range(
            (curr_row * self.wall_length),
            (curr_row * self.wall_length + self.wall_length),
        ):
            for curr_line in range(4, thickness * 4, 4):
                for i in range(4):
                    self.data[
                        height * WIDTH * 4
                        + (curr_cell + 1) * self.wall_width * 4
                        + i
                        - curr_line
                    ] = colore[i]

    def make_image(self, maze: list[list[Cell]]) -> None:
        curr_row = 0
        for row in maze:
            curr_cell = 0
            for cell in row:
                if cell & 0b1:
                    self.print_north_wall(curr_row, curr_cell)
                if cell & 0b0100:
                    self.print_south_wall(curr_row, curr_cell)
                if cell & 0b1000:
                    self.print_west_wall(curr_row, curr_cell)
                if cell & 0b0010:
                    self.print_east_wall(curr_row, curr_cell)

                curr_cell += 1
            curr_row += 1

    def remake_gui(self, generator: BTGnGen) -> None:

        # self.repaint()

        next(generator.gen)
        maze = generator.btg.grid
        self.m.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
        self.img_ptr = self.m.mlx_new_image(self.mlx_ptr, WIDTH, HEIGHT)
        self.data = self.m.mlx_get_data_addr(self.img_ptr)[0]
        self.make_image(maze)
        self.m.mlx_clear_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.img_ptr, 0, 0
        )
        print("Hello")

    def repaint(self) -> None:
        new_img_ptr = self.m.mlx_new_image(self.mlx_ptr, WIDTH, HEIGHT)
        new_data = self.m.mlx_get_data_addr(new_img_ptr)[0]
        for i in range(WIDTH * HEIGHT * 4):
            new_data[i] = 0xFF
        self.m.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, new_img_ptr, 0, 0
        )
        # self.m.mlx_destroy_image(self.mlx_ptr, new_img_ptr)

    def make_gui(self, maze_generator: BackTrackingGenerator) -> None:

        self.m.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        btggen = BTGnGen(maze_generator, maze_generator.get_maze_generator())
        self.m.mlx_loop_hook(
            self.mlx_ptr,
            self.remake_gui,
            btggen,
        )
        self.m.mlx_loop(self.mlx_ptr)
        self.m.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
        self.m.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_release(self.mlx_ptr)
        print("Hello")

    def on_close(self, param) -> None:
        self.m.mlx_loop_exit(self.mlx_ptr)
