"""Core maze generator module with bitmask walls and '42' pattern support."""

import random
import sys
from typing import Any

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8

DIRECTIONS: list[tuple[int, int, int, int]] = [
    (0, -1, NORTH, SOUTH),
    (1, 0, EAST, WEST),
    (0, 1, SOUTH, NORTH),
    (-1, 0, WEST, EAST),
]

PATTERN_42: list[list[int]] = [
    [1, 0, 0, ' ', 1, 1, 1],
    [1, 0, 0, ' ', 0, 0, 1],
    [1, 1, 1, ' ', 1, 1, 1],
    [0, 0, 1, ' ', 1, 0, 0],
    [0, 0, 1, ' ', 1, 1, 1]
]

class MazeError(Exception):
    """Raised when maze generation fails."""

class MazeGenerator:
    """Maze generator class with bitmask walls and '42' pattern support."""

    def __init__(
            self,
            width: int,
            height: int,
            entry: tuple[int, int],
            exit_pos: tuple[int, int],
            perfect: bool = False,
            seed: int | None = None
        ) -> None:
        """Initialize the maze generator and validate dimensions and bounds."""
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_pos = exit_pos
        self.perfect = perfect
        self.seed = seed if seed is not None else random.randint(0, sys.maxsize)