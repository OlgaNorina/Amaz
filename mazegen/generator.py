import random
import sys
from mazegen.exceptions import MazeError
from mazegen.validator import in_bounds, validate_maze_params, get_pattern_mask

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8

DIRECTIONS: list[tuple[int, int, int, int]] = [
    (0, -1, NORTH, SOUTH),
    (1, 0, EAST, WEST),
    (0, 1, SOUTH, NORTH),
    (-1, 0, WEST, EAST),
]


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
        validate_maze_params(width, height, entry, exit_pos)
        self.width: int = width
        self.height: int = height
        self.entry: tuple[int, int] = entry
        self.exit_pos: tuple[int, int] = exit_pos
        self.perfect: bool = perfect
        self.seed: int | None = (
            seed if seed is not None else random.randint(0, sys.maxsize)
        )
        self.rng: random.Random = random.Random(self.seed)
        self.pattern_cells: set[tuple[int, int]] = set()
        self.maze: list[list[int]] = []
        self.solution: str = ""

    def _get_unvisited_neighbors(
            self, x: int, y: int, visited: set[tuple[int, int]]
    ) -> list[tuple[int, int, int, int]]:
        """Return valid unvisited neighbors as (nx, ny, wall, opposite)."""
        neighbors: list[tuple[int, int, int, int]] = []
        for dx, dy, wall, opposite in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if (
                in_bounds(nx, ny, self.width, self.height)
                and (nx, ny) not in visited
                and (nx, ny) not in self.pattern_cells
            ):
                neighbors.append((nx, ny, wall, opposite))
        return neighbors

    def generate(self) -> None:
        self.generate_perfect()
        if not self.perfect:
            self._add_loops()

    def generate_perfect(self) -> None:
        self.maze = [
            [15 for _ in range(self.width)] for _ in range(self.height)
        ]
        self.pattern_cells = get_pattern_mask(
            self.width, self.height, self.entry, self.exit_pos
        )

        visited: set[tuple[int, int]] = set()
        stack: list[tuple[int, int]] = []

        start_cell = self.entry
        visited.add((start_cell))
        stack.append((start_cell))

        while stack:
            x, y = stack[-1]
            # Choose a random unvisited neighbour, open the wall, push it.
            neighbors = self._get_unvisited_neighbors(x, y, visited)
            if neighbors:
                nx, ny, wall, opposite = self.rng.choice(neighbors)
                self.maze[y][x] &= ~wall
                self.maze[ny][nx] &= ~opposite
                visited.add((nx, ny))
                stack.append((nx, ny))
            else:
                # Backtrack when no unvisited neighbour remains.
                stack.pop()

        # Ensure every non-pattern cell is visited/reachable.
        expected_cells = {
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
        } - self.pattern_cells
        if visited != expected_cells:
            raise MazeError("Maze generation is incomplete")

    def _is_valid_3x3(self) -> bool:
        """Return True if no 3x3 area is completely open."""
        for y_start in range(self.height - 2):
            for x_start in range(self.width - 2):
                has_internal_wall = False
                for dy in range(3):
                    for dx in range(3):
                        cell = self.maze[y_start + dy][x_start + dx]
                        if dx < 2 and (cell & EAST):
                            has_internal_wall = True
                        if dy < 2 and (cell & SOUTH):
                            has_internal_wall = True
                if not has_internal_wall:
                    return False
        return True

    def _add_loops(self) -> None:
        """Remove dead-ends to create loops without 3x3 open areas."""
        while True:
            removed = False
            cells: list[tuple[int, int]] = [
                (x, y)
                for y in range(self.height)
                for x in range(self.width)
                if (x, y) not in self.pattern_cells
            ]
            self.rng.shuffle(cells)

            for x, y in cells:
                if (self.maze[y][x] & 0xF).bit_count() != 3:
                    continue
                directions = list(DIRECTIONS)
                self.rng.shuffle(directions)

                directions.sort(
                    key=lambda d: (
                        (self.maze[y + d[1]][x + d[0]] & 0xF).bit_count()
                        if in_bounds(
                            x + d[0], y + d[1], self.width, self.height
                        )
                        and (x + d[0], y + d[1]) not in self.pattern_cells
                        else -1
                    ),
                    reverse=True,
                )

                for dx, dy, wall, opposite in directions:
                    nx, ny = x + dx, y + dy
                    if (
                        in_bounds(nx, ny, self.width, self.height)
                        and (nx, ny not in self.pattern_cells)
                        and (self.maze[y][x] & wall)
                    ):
                        # Temporary break the wall
                        self.maze[y][x] &= ~wall
                        self.maze[ny][nx] &= ~opposite

                        # Check is there at least one wall
                        if not self._is_valid_3x3():
                            # If not, return the wall
                            self.maze[y][x] |= wall
                            self.maze[ny][nx] |= opposite
                        else:
                            removed = True
                            break
            if not removed:
                break
