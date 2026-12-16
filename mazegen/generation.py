# MazeGenerator Class (wall, pattern 42, DFS, Pac-Man, BFS)
"""Common generator contract; generators mutate the supplied Maze."""
from abc import ABC, abstractmethod


class MazeGenerator(ABC):
    @abstractmethod
    def generate(self, maze):
        """Generate passages in maze. Use a local random.Random(maze.seed)."""
        raise NotImplementedError
    
"""@dataclass(frozen=True)
class MazeConfig:
    width: int
    height: int
    entry: tuple[int, int]
    exit_pos: tuple[int, int]
    output_file: str
    perfect: bool = False
    seed: int | None = None

        """