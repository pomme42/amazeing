from typing import Any, Generator

from mlx.mlx import Mlx
from src.amazeing.maze_generation import BFS
from src.amazeing.maze_generation import BaseConfig as Config
from src.amazeing.maze_generation import Cell, Direction, Maze, MazeGenerator


class MazeGenerators:
    """
    class to hold the currently used mazegenerator class and its generator
    """

    def __init__(
        self,
        maze_generator: MazeGenerator,
        gen: Generator[tuple[tuple[int, int], Direction | None], None, None],
    ):
        """
        intitailizes the class
        holds the mazegenerator class, for its grid and
        holds the generator itself to get next action
        """
        self.maze_generator = maze_generator
        self.gen = gen


class GUI:
    """
    Makes and displays a graphical interface using the mlx library.
    instantiate the class with a Config class
    Start the gui by running make_gui()
    """

    BYTES_PER_PIXEL = 4
    WIDTH = 1600
    HEIGHT = 1600
    EXTRA_BUTTON_SPACE = 200
    THICKNESS = 3
    BLANKCOLOR = b"\x00\x00\x00\x00"
    COLORS = [
        b"\xa9\xd4\x00\xff",
        b"\xff\x55\x55\xff",
        b"\x41\xff\x00\xff",
        b"\x00\x3a\x6b\xff",
        b"\x00\x5c\xf3\xff",
    ]
    BGCOLORS = [
        b"\x14\x0f\x0f\xff",
        b"\x4a\x00\x00\xff",
        b"\x0a\x0a\x0a\xff",
        b"\xc8\xe6\xf5\xff",
        b"\x02\x0c\x1a\xff",
    ]
    ENCOLORS = [
        b"\x00\xff\x00\xff",
        b"\x00\xff\x00\xff",
        b"\xff\x00\x00\xff",
        b"\x00\xff\x00\xff",
        b"\x00\xff\x00\xff",
    ]

    EXCOLORS = [
        b"\x00\x00\xff\xff",
        b"\x00\x00\xff\xff",
        b"\x00\x00\xff\xff",
        b"\x00\x00\xff\xff",
        b"\xff\x00\x00\xff",
    ]
    FTCOLORS = [
        b"\xa9\xd4\x00\xff",
        b"\xff\x55\x55\xff",
        b"\x41\xff\x00\xff",
        b"\x00\x3a\x6b\xff",
        b"\x00\x5c\xf3\xff",
    ]

    def __init__(self, config: Config) -> None:
        """
        initialises the gui
        sets wall length and width
        sets all mlx pointers
        sets current theme and colors
        sets maze to default value
        sets config to the given config
        initializes isfinished and printpath to False
        calculates Cell offset
        sets print full image to True
        """
        self.wall_width, self.wall_length = self.get_maze_size(
            config.WIDTH, config.HEIGHT
        )
        (
            self.m,
            self.mlx_ptr,
            self.win_ptr,
            self.img_ptr,
            self.entry_exit_img_ptr,
            self.path_img_ptr,
            self.data,
        ) = self.init_mlx()
        self.theme = 0
        self.wall_color = self.COLORS[0]
        self.background_color = self.BGCOLORS[0]
        self.maze = Maze([[Cell.ALL_OPEN]], config)
        self.config = config
        self.isfinished = False
        self.printpath = False
        self.CELL_OFFSET = min(self.wall_length // 5, self.wall_width // 5)
        self.b_print_full_image = True

    @classmethod
    def get_maze_size(cls, width: int, height: int) -> tuple[int, int]:
        """
        Calculates how high and wide a cell is,
        based on the window size and the amount of cells
        """
        width_wall = cls.WIDTH // width
        height_wall = cls.HEIGHT // height
        return (width_wall, height_wall)

    @classmethod
    def init_mlx(cls) -> tuple[Mlx, Any, Any, Any, Any, Any, memoryview]:
        """Initializes all neccessary mlx pointers and returns them"""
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
        entry_exit_img_ptr = m.mlx_new_image(
            mlx_ptr, cls.WIDTH, cls.HEIGHT + cls.EXTRA_BUTTON_SPACE
        )
        path_image_ptr = m.mlx_new_image(
            mlx_ptr, cls.WIDTH, cls.HEIGHT + cls.EXTRA_BUTTON_SPACE
        )
        data = m.mlx_get_data_addr(img_ptr)[0]
        m.mlx_do_key_autorepeatoff(mlx_ptr)
        return (
            m,
            mlx_ptr,
            win_ptr,
            img_ptr,
            entry_exit_img_ptr,
            path_image_ptr,
            data,
        )

    def print_north_wall(
        self, curr_row: int, curr_cell: int, color: bytes, is_break: bool
    ) -> None:
        """
        Takes a cell's position and sets img_ptr's data
        to have a solid wall north of the given position
        of the given color.
        (can be bg color or wall color)
        """
        for curr_line in range(self.THICKNESS):
            offset = (
                curr_line * self.WIDTH
                + curr_row * self.wall_length * self.WIDTH
                + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            offset_end = offset + self.wall_width * self.BYTES_PER_PIXEL
            if is_break is True:
                offset += self.THICKNESS * self.BYTES_PER_PIXEL
                offset_end -= self.THICKNESS * self.BYTES_PER_PIXEL
                color_bytes = color * (self.wall_width - self.THICKNESS * 2)
            else:
                if curr_cell != 0 and curr_cell != self.config.WIDTH:
                    offset -= self.THICKNESS * self.BYTES_PER_PIXEL
                    offset_end += self.THICKNESS * self.BYTES_PER_PIXEL
                    color_bytes = color * (
                        self.wall_width + self.THICKNESS * 2
                    )
                else:
                    if curr_cell == 0:
                        offset_end += self.THICKNESS * self.BYTES_PER_PIXEL
                        color_bytes = color * (
                            self.wall_width + self.THICKNESS
                        )
                    elif curr_cell == self.config.WIDTH:
                        offset -= self.THICKNESS * self.BYTES_PER_PIXEL
                        color_bytes = color * (
                            self.wall_width + self.THICKNESS
                        )
                    else:
                        offset -= self.THICKNESS * self.BYTES_PER_PIXEL
                        offset_end += self.THICKNESS * self.BYTES_PER_PIXEL
                        color_bytes = color * (
                            self.wall_width + self.THICKNESS * 2
                        )
            self.data[offset:offset_end] = color_bytes

    def print_south_wall(
        self, curr_row: int, curr_cell: int, color: bytes, is_break: bool
    ) -> None:
        """
        Takes a cell's position and sets img_ptr's data
        to have a solid wall south of the given position
        of the given color.
        (can be bg color or wall color)
        """
        for curr_line in range(1, self.THICKNESS + 1):
            offset = (
                curr_line * self.WIDTH * -1
                + (curr_row + 1) * self.wall_length * self.WIDTH
                + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            offset_end = offset + self.wall_width * self.BYTES_PER_PIXEL
            if is_break is True:
                offset += self.THICKNESS * self.BYTES_PER_PIXEL
                offset_end -= self.THICKNESS * self.BYTES_PER_PIXEL
                color_bytes = color * (self.wall_width - self.THICKNESS * 2)
            else:
                if curr_cell == 0:
                    offset_end += self.THICKNESS * self.BYTES_PER_PIXEL
                    color_bytes = color * (self.wall_width + self.THICKNESS)
                elif curr_cell == self.config.WIDTH:
                    offset -= self.THICKNESS * self.BYTES_PER_PIXEL
                    color_bytes = color * (self.wall_width + self.THICKNESS)
                else:
                    offset -= self.THICKNESS * self.BYTES_PER_PIXEL
                    offset_end += self.THICKNESS * self.BYTES_PER_PIXEL
                    color_bytes = color * (
                        self.wall_width + self.THICKNESS * 2
                    )
            self.data[offset:offset_end] = color_bytes

    def print_west_wall(
        self, curr_row: int, curr_cell: int, color: bytes, is_break: bool
    ) -> None:
        """
        Takes a cell's position and sets img_ptr's data
        to have a solid wall west of the given position
        of the given color.
        (can be bg color or wall color)
        """
        height_begin = curr_row * self.wall_length
        height_end = curr_row * self.wall_length + self.wall_length
        if is_break is True:
            height_begin += self.THICKNESS
            height_end -= self.THICKNESS
        elif curr_row == 0:
            height_end += self.THICKNESS
        elif curr_row == self.config.HEIGHT - 1:
            height_begin -= self.THICKNESS
        else:
            height_begin -= self.THICKNESS
            height_end += self.THICKNESS
        for height in range(height_begin, height_end):
            offset = (
                height * self.WIDTH + curr_cell * self.wall_width
            ) * self.BYTES_PER_PIXEL
            offset_end = offset + self.THICKNESS * self.BYTES_PER_PIXEL
            self.data[offset:offset_end] = color * self.THICKNESS

    def print_east_wall(
        self, curr_row: int, curr_cell: int, color: bytes, is_break: bool
    ) -> None:
        """
        Takes a cell's position and sets img_ptr's data
        to have a solid wall east of the given position
        of the given color.
        (can be bg color or wall color)
        """
        height_begin = curr_row * self.wall_length
        height_end = curr_row * self.wall_length + self.wall_length
        if is_break is True:
            height_begin += self.THICKNESS
            height_end -= self.THICKNESS
        elif curr_row == 0:
            height_end += self.THICKNESS
        elif curr_row == self.config.HEIGHT - 1:
            height_begin -= self.THICKNESS
        else:
            height_begin -= self.THICKNESS
            height_end += self.THICKNESS

        for height in range(height_begin, height_end):
            offset = (
                height * self.WIDTH + (curr_cell + 1) * self.wall_width
            ) * self.BYTES_PER_PIXEL
            offset_begin = offset - self.THICKNESS * self.BYTES_PER_PIXEL
            self.data[offset_begin:offset] = color * self.THICKNESS

    def print_cell(
        self, curr_row: int, curr_cell: int, data: memoryview, color: bytes
    ) -> None:
        """
        Takes a cell's position the data to write to and the color
        and sets the given data to have a solid filled in cell
        at the given position
        """
        for height in range(
            (curr_row * self.wall_length) + self.CELL_OFFSET,
            (curr_row * self.wall_length + self.wall_length)
            - self.CELL_OFFSET,
        ):
            west_offset = (
                height * self.WIDTH
                + curr_cell * self.wall_width
                + self.CELL_OFFSET
            ) * self.BYTES_PER_PIXEL
            east_offset = (
                height * self.WIDTH
                + (curr_cell + 1) * self.wall_width
                - self.CELL_OFFSET
            ) * self.BYTES_PER_PIXEL
            data[west_offset:east_offset] = color * (
                (east_offset - west_offset) // self.BYTES_PER_PIXEL
            )

    def make_image(self) -> None:
        """
        Goes through the entire maze grid and sets walls wherever necessary
        """
        curr_row = 0
        for row in self.maze.grid:
            curr_cell = 0
            for cell in row:
                if cell & Cell.NORTH_CLOSED:
                    self.print_north_wall(
                        curr_row, curr_cell, self.wall_color, False
                    )
                if cell & Cell.SOUTH_CLOSED:
                    self.print_south_wall(
                        curr_row, curr_cell, self.wall_color, False
                    )
                if cell & Cell.WEST_CLOSED:
                    self.print_west_wall(
                        curr_row, curr_cell, self.wall_color, False
                    )
                if cell & Cell.EAST_CLOSED:
                    self.print_east_wall(
                        curr_row, curr_cell, self.wall_color, False
                    )

                curr_cell += 1
            curr_row += 1

    def make_extry_exit_image(self) -> None:
        """
        Goes through the entire maze grid and fills the entry point,
        exit point and 42 cells.
        """
        curr_row = 0
        data = self.m.mlx_get_data_addr(self.entry_exit_img_ptr)[0]
        for row in self.maze.grid:
            curr_cell = 0
            for cell in row:
                if (curr_cell, curr_row) == self.config.ENTRY:
                    self.print_cell(
                        curr_row, curr_cell, data, self.ENCOLORS[self.theme]
                    )
                if (curr_cell, curr_row) == self.config.EXIT:
                    self.print_cell(
                        curr_row, curr_cell, data, self.EXCOLORS[self.theme]
                    )
                if (
                    curr_cell,
                    curr_row,
                ) in self.maze_gen.maze_generator.config.get_cells_42():
                    self.print_cell(
                        curr_row, curr_cell, data, self.FTCOLORS[self.theme]
                    )
                curr_cell += 1
            curr_row += 1

    def make_path_image(self) -> None:
        """
        Starts at the entry point and ends at the exit point,
        printing cells along the path between them
        """
        curr_col, curr_row = self.config.ENTRY
        data = self.m.mlx_get_data_addr(self.path_img_ptr)[0]
        color = self.COLORS[self.theme]
        data[:] = self.BLANKCOLOR * (len(self.data) // self.BYTES_PER_PIXEL)
        steps = BFS.solve(self.maze, self.config.ENTRY, self.config.EXIT)
        if not steps:
            return
        for step in steps:
            if step == Direction.UP:
                curr_row -= 1
            if step == Direction.RIGHT:
                curr_col += 1
            if step == Direction.DOWN:
                curr_row += 1
            if step == Direction.LEFT:
                curr_col -= 1
            if (curr_col, curr_row) == self.config.EXIT:
                break
            self.print_cell(curr_row, curr_col, data, color)

    def delete_corner(self, coords: tuple[int, int]) -> None:
        """
        When breaking walls, since it breaks shorter than it makes,
        corners sometimes dont get deleted. This function deals with that
        """
        data_index = (
            coords[1] * self.wall_length * self.WIDTH
            + coords[0] * self.wall_width
        ) * self.BYTES_PER_PIXEL
        first__offset = data_index - (self.THICKNESS * self.BYTES_PER_PIXEL)
        first_offset_end = data_index + (self.THICKNESS * self.BYTES_PER_PIXEL)
        for i in range(-self.THICKNESS, self.THICKNESS):
            offset = first__offset + i * self.WIDTH * self.BYTES_PER_PIXEL
            offset_end = (
                first_offset_end + i * self.WIDTH * self.BYTES_PER_PIXEL
            )
            self.data[offset:offset_end] = (
                self.background_color * self.THICKNESS * 2
            )

    def is_top_left_floating_square(self, coords: tuple[int, int]) -> bool:
        """
        checks to see if there might be an undeleted corner
        top left of this cell
        """
        if (
            coords[0] <= 0
            or coords[0] >= self.config.WIDTH
            or coords[1] <= 0
            or coords[1] >= self.config.HEIGHT
        ):
            return False
        if (
            self.maze.is_direction_available(coords, Direction.LEFT) is True
            and self.maze.is_direction_available(coords, Direction.UP) is True
            and self.maze.is_direction_available(
                (coords[0] - 1, coords[1] - 1), Direction.RIGHT
            )
            is True
            and self.maze.is_direction_available(
                (coords[0] - 1, coords[1] - 1), Direction.DOWN
            )
            is True
        ):
            return True
        else:
            return False

    def print_one_wall(
        self,
        coords: tuple[int, int],
        direction: Direction,
        color: bytes,
        is_break: bool,
    ) -> None:
        """
        To print faster this function is used to delete or make 1 wall
        """
        if direction == Direction.UP:
            self.print_north_wall(coords[1], coords[0], color, is_break)
            self.print_south_wall(coords[1] - 1, coords[0], color, is_break)
        if direction == Direction.DOWN:
            self.print_south_wall(coords[1], coords[0], color, is_break)
            self.print_north_wall(coords[1] + 1, coords[0], color, is_break)
        if direction == Direction.LEFT:
            self.print_west_wall(coords[1], coords[0], color, is_break)
            self.print_east_wall(coords[1], coords[0] - 1, color, is_break)
        if direction == Direction.RIGHT:
            self.print_east_wall(coords[1], coords[0], color, is_break)
            self.print_west_wall(coords[1], coords[0] + 1, color, is_break)
        if is_break is True:
            if self.is_top_left_floating_square(coords) is True:
                self.delete_corner(coords)
            if (
                self.is_top_left_floating_square((coords[0] + 1, coords[1]))
                is True
            ):
                self.delete_corner((coords[0] + 1, coords[1]))
            if (
                self.is_top_left_floating_square((coords[0], coords[1] + 1))
                is True
            ):
                self.delete_corner((coords[0], coords[1] + 1))
            if (
                self.is_top_left_floating_square(
                    (coords[0] + 1, coords[1] + 1)
                )
                is True
            ):
                self.delete_corner((coords[0] + 1, coords[1] + 1))

    def break_or_make_wall(
        self, next_dir: tuple[tuple[int, int], Direction | None]
    ) -> None:
        """
        First decide if the wall should be made or broken before
        printing
        """
        coords = next_dir[0]
        direction = next_dir[1]

        if direction is None:
            return
        if self.maze.is_direction_available(coords, direction) is True:
            self.print_one_wall(coords, direction, self.background_color, True)
        else:
            self.print_one_wall(coords, direction, self.wall_color, False)

    def print_image(
        self, next_dir: tuple[tuple[int, int], Direction | None] | None
    ) -> None:
        """
        Main printing function.
        Puts every image printed onto the window to display.
        """
        self.m.mlx_sync(self.mlx_ptr, self.m.SYNC_IMAGE_WRITABLE, self.img_ptr)
        if self.config.FAST is True:
            if self.b_print_full_image is True:
                self.data[:] = self.background_color * (
                    len(self.data) // self.BYTES_PER_PIXEL
                )
                self.make_image()
            if next_dir is not None:
                self.break_or_make_wall(next_dir)
        else:
            self.data[:] = self.background_color * (
                len(self.data) // self.BYTES_PER_PIXEL
            )
            self.make_image()
        self.m.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.img_ptr, 0, 0
        )
        self.m.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.entry_exit_img_ptr, 0, 0
        )
        if self.printpath is True:
            self.m.mlx_put_image_to_window(
                self.mlx_ptr, self.win_ptr, self.path_img_ptr, 0, 0
            )
        self.m.mlx_string_put(
            self.mlx_ptr,
            self.win_ptr,
            self.WIDTH // 2 - 300,
            self.HEIGHT + self.EXTRA_BUTTON_SPACE // 2,
            int.from_bytes(self.wall_color[:-1], "big"),
            "1: reset     2: toggle path     3: toggle theme     5: quit",
        )

    def frame(self, param: Any) -> None:
        """
        Calls the correct printing function depending on whether there should
        be animation or it should print instantly.
        Is called repeatedly by the mlx_loop.
        """
        self.maze.grid = self.maze_gen.maze_generator.grid
        try:
            if self.config.INSTANT is False:
                next_dir = next(self.maze_gen.gen)
                self.isfinished = False
                self.print_image(next_dir)
                self.b_print_full_image = False
            elif self.config.INSTANT is True and self.isfinished is True:
                raise StopIteration("Already generated Maze")
            else:
                self.maze.grid = (
                    self.maze_gen.maze_generator.generate_maze().grid
                )
                self.print_image(None)
                self.isfinished = True

        except StopIteration:
            self.isfinished = True

    def make_gui(self) -> None:
        """
        Main function. Sets up the mlx_loop with every command and
        starts the loop here. When the loop exits,
        destroys and realeses all ptrs.
        """
        self.m.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        self.m.mlx_hook(self.win_ptr, 2, 1, self.button_pressed, None)
        maze_generator = MazeGenerator(self.config)
        self.maze_gen = MazeGenerators(
            maze_generator, maze_generator.get_maze_generator()
        )
        self.maze.grid = self.maze_gen.maze_generator.grid
        self.make_extry_exit_image()
        self.m.mlx_loop_hook(self.mlx_ptr, self.frame, None)
        self.m.mlx_loop(self.mlx_ptr)
        self.m.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
        self.m.mlx_destroy_image(self.mlx_ptr, self.entry_exit_img_ptr)
        self.m.mlx_destroy_image(self.mlx_ptr, self.path_img_ptr)

        self.m.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_release(self.mlx_ptr)

    def reset_seed(self) -> None:
        """
        Makes a new seed and generates a new maze based on that.
        """
        self.config.regenerate_seed()
        maze_generator = MazeGenerator(self.config)
        self.maze_gen = MazeGenerators(
            maze_generator, maze_generator.get_maze_generator()
        )
        self.printpath = False
        self.isfinished = False
        self.b_print_full_image = True

    def toggle_path(self) -> None:
        """
        Toggles the solved path on and off
        """
        self.printpath = not self.printpath
        self.b_print_full_image = True
        self.make_path_image()
        self.print_image(None)

    def change_wall_color(self) -> None:
        """
        When toggling through the themes, change the wall color
        """
        self.wall_color = self.COLORS[self.theme]

    def change_background_color(self) -> None:
        """
        When toggling through the themes, change the background color
        """
        self.background_color = self.BGCOLORS[self.theme]

    def change_theme(self) -> None:
        """
        Toggles through every color theme
        """
        if self.theme == 4:
            self.theme = 0
        else:
            self.theme += 1

        self.make_path_image()
        self.change_background_color()
        self.change_wall_color()
        self.make_extry_exit_image()
        self.b_print_full_image = True
        self.print_image(None)

    def button_pressed(self, keycode: int, param: Any) -> None:
        """
        Depending on which button is pressed do a different function
        """
        if keycode == 51:  # 3
            self.change_theme()
        if keycode == 53:  # 5
            self.on_close(param)
        if keycode == 49:  # 1
            self.reset_seed()
        if keycode == 50:  # 2
            self.toggle_path()

    def on_close(self, param: Any) -> None:
        """
        exit the gui loop when this function is called
        """
        self.m.mlx_loop_exit(self.mlx_ptr)
        self.m.mlx_do_key_autorepeaton(self.mlx_ptr)
