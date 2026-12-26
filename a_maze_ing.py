"""Main entry point for the A-Maze-ing maze generator."""

import sys
from mazegen import MazeError, MazeGenerator
from output.renderer import render_maze, PATTERN_COLORS, WALL_COLORS
from parsing.parser import load_config
from output.hex_format import maze_in_hex
from solver.bfs_algo import solver


def run_maze(config: dict) -> MazeGenerator:
    """Load config, generate maze, solve it, and save to hex file."""
    generator = MazeGenerator(
        width=config["WIDTH"],
        height=config["HEIGHT"],
        entry=config["ENTRY"],
        exit_pos=config["EXIT"],
        perfect=config["PERFECT"],
        seed=config["SEED"],
    )
    generator.generate_perfect()
    solver(generator)
    maze_in_hex(generator, config["OUTPUT_FILE"])

    return generator


def run_menu(gen: MazeGenerator, config: dict) -> None:
    """Display the maze and handle interactive terminal commands."""
    show_path = True
    wall_idx = 0
    pattern_idx = 0

    while True:

        # print("\33[H", end="", flush=True)
        # print("\33[J", end="", flush=True)
        # print("\033[H\033[2J\033[3J", end="", flush=True)
        print(
            render_maze(
                gen,
                show_path=show_path,
                wall_color=WALL_COLORS[wall_idx],
                pattern_color=PATTERN_COLORS[pattern_idx],
            )
        )
        print("1. Re-generate a new maze")
        print(f"2. {'Hide' if show_path else 'Show'} the shortest path")
        print("3. Rotate the wall colours")
        print(
            "4. Rotate the pattern colours" if gen.pattern_cells else "5. Quit"
        )
        print("5. Quit" if gen.pattern_cells else "", end="")

        try:
            choice = input("Choice? (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if choice == "1":
            gen = run_maze(config)
        elif choice in ("2", "3", "4"):
            lines_counter = gen.height * 2 + 6
            print(f"\033[{lines_counter}A\033[J", end="", flush=True)
            if choice == "2":
                show_path = not show_path
            elif choice == "3":
                wall_idx = (wall_idx + 1) % len(WALL_COLORS)
            elif choice == "4":
                pattern_idx = (pattern_idx + 1) % len(PATTERN_COLORS)
        elif choice == "5":
            break


def main() -> int:
    """Run the A-Maze-ing application."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>", file=sys.stderr)
        return 1

    try:
        config = load_config(sys.argv[1])
        generator = run_maze(config)
        run_menu(generator, config)
    except (ValueError, OSError, KeyError, MazeError) as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    except Exception as err:
        print(f"Unexpected error: {err}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
