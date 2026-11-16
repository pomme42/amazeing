from mlx import Mlx
from amazeing import Cell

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


def get_maze_size(maze: list[list[Cell]]) -> tuple[int, int]:
    width_wall = WIDTH // len(maze[0])
    height_wall = HEIGHT // len(maze)
    return (width_wall, height_wall)


def print_north_wall(
    curr_row: int,
    curr_cell: int,
    wall_width: int,
    wall_length: int,
    data: memoryview,
) -> None:
    for curr_line in range(thickness):
        for offset in range(
            (
                curr_line * WIDTH
                + curr_row * wall_length * WIDTH
                + curr_cell * wall_width
            )
            * 4,
            (
                curr_line * WIDTH
                + curr_row * wall_length * WIDTH
                + curr_cell * wall_width
                + wall_width
            )
            * 4,
            4,
        ):
            for i in range(4):
                data[offset + i] = colorn[i]


def print_south_wall(
    curr_row: int,
    curr_cell: int,
    wall_width: int,
    wall_length: int,
    data: memoryview,
) -> None:
    for curr_line in range(1, thickness + 1):
        for offset in range(
            (
                curr_line * WIDTH * -1
                + (curr_row + 1) * wall_length * WIDTH
                + curr_cell * wall_width
            )
            * 4,
            (
                curr_line * WIDTH * -1
                + (curr_row + 1) * wall_length * WIDTH
                + curr_cell * wall_width
                + wall_width
            )
            * 4,
            4,
        ):
            for i in range(4):
                data[offset + i] = colors[i]


def print_west_wall(
    curr_row: int,
    curr_cell: int,
    wall_width: int,
    wall_length: int,
    data: memoryview,
) -> None:
    for height in range(
        (curr_row * wall_length),
        (curr_row * wall_length + wall_length),
    ):
        for curr_line in range(0, thickness * 4, 4):
            for i in range(4):
                data[
                    height * WIDTH * 4
                    + curr_cell * wall_width * 4
                    + i
                    + curr_line
                ] = colorw[i]


def print_east_wall(
    curr_row: int,
    curr_cell: int,
    wall_width: int,
    wall_length: int,
    data: memoryview,
) -> None:
    for height in range(
        (curr_row * wall_length),
        (curr_row * wall_length + wall_length),
    ):
        for curr_line in range(4, thickness * 4, 4):
            for i in range(4):
                data[
                    height * WIDTH * 4
                    + (curr_cell + 1) * wall_width * 4
                    + i
                    - curr_line
                ] = colore[i]


def make_image(
    wall_width: int, wall_length: int, data: memoryview, maze: list[list[Cell]]
) -> None:
    curr_row = 0
    for row in maze:
        curr_cell = 0
        for cell in row:
            if cell & 0b1:
                print_north_wall(
                    curr_row, curr_cell, wall_width, wall_length, data
                )
            if cell & 0b0100:
                print_south_wall(
                    curr_row, curr_cell, wall_width, wall_length, data
                )
            if cell & 0b1000:
                print_west_wall(
                    curr_row, curr_cell, wall_width, wall_length, data
                )
            if cell & 0b0010:
                print_east_wall(
                    curr_row, curr_cell, wall_width, wall_length, data
                )

            curr_cell += 1
        curr_row += 1


def make_gui(maze: list[list[Cell]]) -> None:
    m = Mlx()

    mlx_ptr = m.mlx_init()
    win_ptr = m.mlx_new_window(mlx_ptr, WIDTH, HEIGHT, "Game loop")
    img_ptr = m.mlx_new_image(mlx_ptr, WIDTH, HEIGHT)
    data, bits_per_pixel, size_line, img_format = m.mlx_get_data_addr(img_ptr)

    wall_width, wall_length = get_maze_size(maze)
    make_image(wall_width, wall_length, data, maze)
    m.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, 0, 0)
    m.mlx_hook(win_ptr, 33, 0, on_close, None)
    m.mlx_loop(mlx_ptr)


def on_close(param) -> None:
    m.mlx_loop_exit(mlx_ptr)


if __name__ == "__main__":
    make_gui()
