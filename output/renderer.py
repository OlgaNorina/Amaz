"""Human-readable ASCII renderer."""
from mazegen.generator import EAST, NORTH, SOUTH, WEST, MazeGenerator

COLORS: dict[str, str] = {
    "reset": "\033[0m",
    "white": "\033[97m",
    "cyan": "\033[96m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "yellow": "\033[93m",
    "green": "\033[92m",
    "red": "\033[91m",
}

WALL_COLORS: list[str] = ["white", "cyan", "blue", "magenta", "yellow"]
PATTERN_COLORS: list[str] = ["magenta", "cyan", "yellow", "blue"]


def get_cells(gen: MazeGenerator) -> set[tuple[int, int]]:
    """Convert the solution string ('N', 'E', 'S', 'W') into cell coords."""
    x, y = gen.entry
    cells: set[tuple[int, int]] = {(x, y)}
    moves: dict[str, tuple[int, int]] = {
        "N": (0, -1),
        "E": (1, 0),
        "S": (0, 1),
        "W": (-1, 0),
    }

    for step in gen.solution:
        dx, dy = moves[step]
        x += dx
        y += dy
        cells.add((x, y))
    return cells


def render_maze(
        gen: MazeGenerator,
        show_path: bool = True,
        wall_color: str = 'white',
        pattern_color: str = 'yellow',
) -> str:
    """Render walls, '42' pattern, entry, exit, and optional shortest path."""
    result: list[str] = []
    path_cells = get_cells(gen) if show_path else set()

    wall = COLORS[wall_color]
    path = COLORS[pattern_color]
    reset = COLORS["reset"]

    for y in range(gen.height):
        top_line = ""
        for x in range(gen.width):
            cell = gen.maze[y][x]
            pos = (x, y)
            if cell & NORTH:
                top_line += f"{wall}+---{reset}"
            elif pos in path_cells and (x, y - 1) in path_cells:
                top_line += f"{wall}+{reset}{COLORS['yellow']} * {reset}"
            else:
                top_line += f"{wall}+{reset}   "
        top_line += f"{wall}+{reset}"
        result.append(top_line)

        middle_line = ""
        for x in range(gen.width):
            cell = gen.maze[y][x]
            middle_line += f"{wall}| {reset}" if (cell & WEST) else "  "
            pos = (x, y)
            if pos == gen.entry:
                middle_line += f"{COLORS['green']}S {reset}"
            elif pos == gen.exit_pos:
                middle_line += f"{COLORS['red']}E {reset}"
            elif (x, y) in gen.pattern_cells:
                middle_line += f"{path}##{reset}"
            elif (x, y) in path_cells:
                middle_line += f"{COLORS['yellow']}* {reset}"
            else:
                middle_line += "  "

        last_cell = gen.maze[y][gen.width - 1]
        middle_line += f"{wall}|{reset}" if (last_cell & EAST) else " "
        result.append(middle_line)

    bottom_line = ""
    last_y = gen.height - 1
    for x in range(gen.width):
        cell = gen.maze[last_y][x]
        if cell & SOUTH:
            bottom_line += f"{wall}+---{reset}"
        else:
            bottom_line += f"{wall}+{reset}   "
    bottom_line += f"{wall}+{reset}"
    result.append(bottom_line)

    return "\n".join(result)
