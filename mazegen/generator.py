"""Public generator independent of the terminal and configuration files."""

from collections.abc import Callable
from random import Random
import sys

from .algorithms import Graph, dead_end, dfs, prim
from .grid import CLOSED, Grid, Point, carve, neighbours, open_square
from .grid import shortest_path
from .pattern import place_pattern

Frame = Callable[[Grid, set[Point]], None]
# 500 x 500 takes a few seconds; much larger boards run out of memory.
MAX_CELLS = 250_000


# [Mykhailo] The public class holds the settings, wall grid,
# shortest route and coordinates of the digits.
class MazeGenerator:
    """Generate a seeded DFS or Prim maze and expose its shortest path."""

    # [Mykhailo] Validate direct calls from other Python projects.
    # Those callers can bypass the configuration parser.
    def __init__(self, width: int, height: int, entry: Point = (0, 0),
                 exit_pos: Point | None = None, perfect: bool = False,
                 seed: int | None = None, algorithm: str = "DFS") -> None:
        """Set dimensions, endpoints, mode, random seed and tree algorithm."""
        if width < 1 or height < 1:
            raise ValueError("Dimensions must be positive")
        if width * height > MAX_CELLS:
            raise ValueError(f"Maze too large: at most {MAX_CELLS} cells")
        if exit_pos is None:
            exit_pos = width - 1, height - 1
        for x, y in (entry, exit_pos):
            if not (0 <= x < width and 0 <= y < height):
                raise ValueError("Endpoint outside the maze")
        if entry == exit_pos:
            raise ValueError("Entry and exit must differ")
        if algorithm.upper() not in ("DFS", "PRIM"):
            raise ValueError("ALGORITHM must be DFS or PRIM")
        if not perfect and (width - 1) * (height - 1) < 2:
            raise ValueError("Pac-Man needs space for two independent loops")
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_pos = exit_pos
        self.perfect = perfect
        self.seed = seed
        self.algorithm = algorithm.upper()
        self.grid: Grid = []
        self.path = ""
        self.pattern = place_pattern(width, height, entry, exit_pos, perfect)

    # [Mykhailo] Reserve the digits and build a spanning tree.
    # Add cycles in playable mode, then solve the finished maze.
    def generate(self, on_step: Frame | None = None) -> tuple[Grid, str]:
        """Build a maze. The optional observer reads the live grid and mask."""
        if not self.pattern:
            print("Warning: 42 does not fit with these dimensions and "
                  "endpoints. Omitting the pattern.", file=sys.stderr)
        graph = {
            (x, y): list(neighbours((x, y), self.width, self.height,
                                    self.pattern))
            for y in range(self.height) for x in range(self.width)
            if (x, y) not in self.pattern
        }
        rng = Random(self.seed)
        tree = dfs if self.algorithm == "DFS" else prim
        for _ in range(32):
            grid = [[CLOSED] * self.width for _ in range(self.height)]
            count = 0
            for start, end in tree(graph, self.entry, rng):
                carve(grid, start, end)
                count += 1
                if on_step:
                    on_step(grid, self.pattern)
            if count != len(graph) - 1:
                raise ValueError("The pattern disconnects the maze")
            if self.perfect or self._braid(grid, graph, rng, on_step):
                self.path = shortest_path(grid, self.entry, self.exit_pos)
                self.grid = grid
                return self.grid, self.path
        raise ValueError("Could not braid this maze. Try another size or seed")

    # [Mykhailo] Give each avoidable dead end a second exit.
    # Each extra passage adds one independent cycle. Open more
    # walls if the board still has fewer than two cycles.
    def _braid(self, grid: Grid, graph: Graph, rng: Random,
               on_step: Frame | None) -> bool:
        """Remove avoidable dead ends and ensure at least two cycles."""
        cells = list(graph)
        rng.shuffle(cells)
        loops = 0
        for point in cells:
            if not dead_end(grid, point) or len(graph[point]) == 1:
                continue
            choices = graph[point].copy()
            rng.shuffle(choices)
            for other in choices:
                if self._try_open(grid, point, other, on_step):
                    loops += 1
                    break
            else:
                return False
        for point in cells:
            if loops >= 2:
                return True
            for other in graph[point]:
                if self._try_open(grid, point, other, on_step):
                    loops += 1
                    break
        return loops >= 2

    # [Mykhailo] Save both masks and restore them if the change
    # opens a 3 by 3 square. Animate only accepted changes.
    def _try_open(self, grid: Grid, start: Point, end: Point,
                  on_step: Frame | None) -> bool:
        """Commit a new passage only if it preserves corridor width."""
        x, y = start
        nx, ny = end
        old, other = grid[y][x], grid[ny][nx]
        carve(grid, start, end)
        if grid[y][x] == old:
            return False
        if open_square(grid, start):
            grid[y][x], grid[ny][nx] = old, other
            return False
        if on_step:
            on_step(grid, self.pattern)
        return True
