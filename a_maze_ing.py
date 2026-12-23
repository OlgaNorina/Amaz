"""Main entry point for the A-Maze-ing maze generator."""

import sys
from mazegen import MazeError, MazeGenerator
from output.renderer import render_maze
from parsing.parser import load_config
from output.hex_format import maze_in_hex


def main() -> int:
    """Run the A-Maze-ing application."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>", file=sys.stderr)
        return 1

    try:
        config = load_config(sys.argv[1])
        generator = MazeGenerator(
            width=config["WIDTH"],
            height=config["HEIGHT"],
            entry=config["ENTRY"],
            exit_pos=config["EXIT"],
            perfect=config["PERFECT"],
            seed=config["SEED"],
        )
        generator.generate_perfect()
        maze_in_hex(generator, config["OUTPUT_FILE"])
    except (ValueError, OSError, KeyError, MazeError) as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    except Exception as err:
        print(f"Unexpected error: {err}", file=sys.stderr)
        return 1

    print(render_maze(generator, show_path=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
