from collections import deque
from mazegen.generator import NORTH, EAST, SOUTH, WEST, MazeGenerator
from mazegen.validator import in_bounds


def solver(gen: MazeGenerator) -> None:
    """Find the shortest valid path from entry to exit using BFS."""

    queue: deque[tuple[int, int, str]] = deque(
        [(gen.entry[0], gen.entry[1], "")]
    )

    visited: set[tuple[int, int]] = {gen.entry}
    moves: list[tuple[int, int, int, str]] = [
        (0, -1, NORTH, "N"),
        (1, 0, EAST, "E"),
        (0, 1, SOUTH, "S"),
        (-1, 0, WEST, "W"),
    ]

    while queue:
        x, y, path = queue.popleft()
        if (x, y) == gen.exit_pos:
            gen.solution = path
            return path

        cell = gen.maze[y][x]
        for dx, dy, wall_bit, direction in moves:
            if not (cell & wall_bit):
                nx, ny = x + dx, y + dy
                if (
                    in_bounds(nx, ny, gen.width, gen.height)
                    and (nx, ny) not in visited
                ):
                    visited.add((nx, ny))
                    queue.append((nx, ny, path + direction))
    gen.solution = ""
                    



    def solve(self) -> str:
        """Find the shortest valid path from entry to exit using BFS."""
        queue: deque[tuple[int, int, str]] = deque(
            [(self.entry[0], self.entry[1], "")]
        )
        visited: set[tuple[int, int]] = {self.entry}
        moves: list[tuple[int, int, int, str]] = [
            (0, -1, NORTH, "N"),
            (1, 0, EAST, "E"),
            (0, 1, SOUTH, "S"),
            (-1, 0, WEST, "W"),
        ]

        while queue:
            x, y, path = queue.popleft()
            if (x, y) == self.exit_pos:
                self.solution = path
                return path

            cell = self.maze[y][x]
            for dx, dy, wall_bit, direction in moves:
                if not (cell & wall_bit):
                    nx, ny = x + dx, y + dy
                    if (
                        in_bounds(nx, ny, self.width, self.height)
                        and (nx, ny) not in visited
                    ):
                        visited.add((nx, ny))
                        queue.append((nx, ny, path + direction))

        self.solution = ""
        return ""
