import sys
from mazegen.exceptions import MazeError

PATTERN_42: list[list[int]] = [
    [1, 0, 0, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1],
    [0, 0, 1, 0, 1, 0, 0],
    [0, 0, 1, 0, 1, 1, 1]
]


def in_bounds(x: int, y: int, width: int, height: int) -> bool:
    """Check if the given coordinates are within the maze bounds."""
    return 0 <= x < width and 0 <= y < height


def validate_maze_params(
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_pos: tuple[int, int]
) -> None:
    """Validate maze dimensions and entry/exit positions."""
    if width < 2 or height < 2:
        raise MazeError("Width and height must be at least 2.")
    if not in_bounds(entry[0], entry[1], width, height):
        raise MazeError("Entry position is out of bounds.")
    if not in_bounds(exit_pos[0], exit_pos[1], width, height):
        raise MazeError("Exit position is out of bounds.")
    if entry == exit_pos:
        raise MazeError("Entry and exit positions must be different.")


def get_pattern_mask(
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_pos: tuple[int, int]
) -> set[tuple[int, int]]:
    """Place the '42' pattern in the maze if it fits."""
    pattern_height = len(PATTERN_42)
    pattern_width = len(PATTERN_42[0])

    if width < pattern_width + 2 or height < pattern_height + 2:
        print(
            "Warning: Maze is too small to fit the '42' pattern. "
            "Skipping pattern placement.",
            file=sys.stderr
        )
        return set()

    start_x = (width - pattern_width) // 2
    start_y = (height - pattern_height) // 2
    cells_42: set[tuple[int, int]] = set()

    for y in range(pattern_height):
        for x in range(pattern_width):
            if PATTERN_42[y][x] == 1:
                cells_42.add((start_x + x, start_y + y))

    if entry in cells_42 or exit_pos in cells_42:
        print(
            "Warning: Entry or exit position overlaps with the '42' pattern. "
            "Skipping pattern placement.",
            file=sys.stderr
        )
        return set()

    return cells_42
