"""Output file writer for A-Maze-ing in hexadecimal format."""

from pathlib import Path
from mazegen.exceptions import MazeError
from mazegen.generator import MazeGenerator


def maze_in_hex(gen: MazeGenerator, output_path: str) -> None:
    """Write the maze hex grid, entry, exit, and solution to a file."""
    hex_lines = [
        "".join(f"{cell:x}" for cell in row) for row in gen.maze
    ]
    entry_str = f"{gen.entry[0]}, {gen.entry[1]}"
    exit_str = f"{gen.exit_pos[0]}, {gen.exit_pos[1]}"

    content = "\n".join(
        [
            *hex_lines,
            "",
            entry_str,
            exit_str,
            # f"{entry_str}\t# entry  (x, y)",
            # f"{exit_str}\t# exit  (x, y)",
            gen.solution,
            "",
        ]
    )

    try:
        Path(output_path).write_text(content, encoding="utf-8")
    except OSError as err:
        raise MazeError(
            f"Failed to write output file '{output_path}': {err}"
        ) from err
