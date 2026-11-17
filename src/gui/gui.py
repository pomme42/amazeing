from mlx import Mlx
from amazeing import Cell
from typing import Any
from amazeing.maze_generation import BackTrackingGenerator
from typing import Generator
from amazeing import Direction


class MazeGenerators:
    def __init__(
        self,
        btg: BackTrackingGenerator,
        gen: Generator[tuple[tuple[int, int], Direction | None], None, None],
    ):
        self.btg = btg
        self.gen = gen


class GUI:
    BYTES_PER_PIXEL = 4
    WIDTH = 1000
    HEIGHT = 1000
    EXTRA_BUTTON_SPACE = 200
    THICKNESS = 3
    COLORS = [b"\xff\x00\x00\xff", b"\x00\xff\x00\xff", b"\x00\x00\xff\xff"]
    BGCOLORS = [b"\x00\x00\x00\xff", b"\xff\xff\xff\xff"]

    def __init__(self, width: int, height: int) -> None:
        self.wall_width, self.wall_length = self.get_maze_size(width, height)
        self.m, self.mlx_ptr, self.win_ptr, self.img_ptr, self.data = (
            self.init_mlx()
        )
        self.background_color = self.BGCOLORS[0]
        self.wall_color = self.COLORS[0]
        self.maze = [[Cell.ALL_OPEN]]

    @classmethod
    def get_maze_size(cls, width, height) -> tuple[int, int]:
        width_wall = cls.WIDTH // width
        height_wall = cls.HEIGHT // height
        return (width_wall, height_wall)

    @classmethod
    def init_mlx(cls) -> tuple[Mlx, Any, Any, Any, memoryview]:
        m = Mlx()

        mlx_ptr = m.mlx_init()
        win_ptr = m.mlx_new_window(
            mlx_ptr,
            cls.WIDTH,
            cls.HEIGHT + cls.EXTRA_BUTTON_SPACE,
            "Game loop",
        )
        img_ptr = m.mlx_new_image(
            mlx_ptr, cls.WIDTH, cls.HEIGHT + cls.EXTRA_BUTTON_SPACE
        )
        data = m.mlx_get_data_addr(img_ptr)[0]
        return (m, mlx_ptr, win_ptr, img_ptr, data)

    def print_north_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for curr_line in range(self.THICKNESS):
            offset = (
                curr_line * self.WIDTH
                + curr_row * self.wall_length * self.WIDTH
                + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            self.data[
                offset : offset + self.wall_width * self.BYTES_PER_PIXEL
            ] = (self.wall_color * self.wall_width)

    def print_south_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for curr_line in range(1, self.THICKNESS + 1):
            offset = (
                curr_line * self.WIDTH * -1
                + (curr_row + 1) * self.wall_length * self.WIDTH
                + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            self.data[
                offset : offset + self.wall_width * self.BYTES_PER_PIXEL
            ] = (self.wall_color * self.wall_width)

    def print_west_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for height in range(
            (curr_row * self.wall_length),
            (curr_row * self.wall_length + self.wall_length),
        ):
            offset = (
                height * self.WIDTH + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            self.data[
                offset : offset + self.THICKNESS * self.BYTES_PER_PIXEL
            ] = (self.wall_color * self.THICKNESS)

    def print_east_wall(
        self,
        curr_row: int,
        curr_cell: int,
    ) -> None:
        for height in range(
            (curr_row * self.wall_length),
            (curr_row * self.wall_length + self.wall_length),
        ):
            offset = (
                height * self.WIDTH + (curr_cell + 1) * self.wall_width
            ) * self.BYTES_PER_PIXEL
            self.data[
                offset - self.THICKNESS * self.BYTES_PER_PIXEL : offset
            ] = (self.wall_color * self.THICKNESS)

    def make_image(self, maze: list[list[Cell]]) -> None:
        curr_row = 0
        for row in maze:
            curr_cell = 0
            for cell in row:
                if cell & Cell.NORTH_CLOSED:
                    self.print_north_wall(curr_row, curr_cell)
                if cell & Cell.SOUTH_CLOSED:
                    self.print_south_wall(curr_row, curr_cell)
                if cell & Cell.WEST_CLOSED:
                    self.print_west_wall(curr_row, curr_cell)
                if cell & Cell.EAST_CLOSED:
                    self.print_east_wall(curr_row, curr_cell)

                curr_cell += 1
            curr_row += 1

    def print_image(self):
        self.m.mlx_sync(self.mlx_ptr, self.m.SYNC_IMAGE_WRITABLE, self.img_ptr)
        self.data[:] = self.background_color * (
            len(self.data) // self.BYTES_PER_PIXEL
        )
        self.make_image(self.maze)
        self.m.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.img_ptr, 0, 0
        )

    def frame(self, generator: MazeGenerators) -> None:
        self.maze = generator.btg.grid
        try:
            next(generator.gen)
            self.print_image()
        except StopIteration:
            pass

    def make_gui(self, maze_generator: BackTrackingGenerator) -> None:

        self.m.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        self.m.mlx_hook(self.win_ptr, 2, 1, self.button_pressed, None)
        maze_gen = MazeGenerators(
            maze_generator, maze_generator.get_maze_generator()
        )
        self.m.mlx_loop_hook(
            self.mlx_ptr,
            self.frame,
            maze_gen,
        )
        self.m.mlx_loop(self.mlx_ptr)
        self.m.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
        self.m.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_release(self.mlx_ptr)

    def on_close(self, param) -> None:
        self.m.mlx_loop_exit(self.mlx_ptr)

    def change_wall_color(self) -> None:
        index = self.COLORS.index(self.wall_color)
        if index == 2:
            self.wall_color = self.COLORS[0]
        else:
            self.wall_color = self.COLORS[index + 1]
        self.print_image()

    def change_background_color(self) -> None:
        if self.background_color == self.BGCOLORS[0]:
            self.background_color = self.BGCOLORS[1]
        else:
            self.background_color = self.BGCOLORS[0]
        self.print_image()

    def button_pressed(self, keycode, param) -> None:
        if keycode == 99:  # c
            self.change_wall_color()
        if keycode == 98:  # b
            self.change_background_color()
