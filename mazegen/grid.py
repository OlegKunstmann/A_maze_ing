"""Wall masks, neighbouring cells and shortest paths."""

from collections import deque
from collections.abc import Iterator

Point = tuple[int, int]
Grid = list[list[int]]
N, E, S, W = 1, 2, 4, 8
CLOSED = N | E | S | W
# Direction, x and y offsets, local wall and opposite wall.
DIRECTIONS = (
    ("N", 0, -1, N, S), ("E", 1, 0, E, W),
    ("S", 0, 1, S, N), ("W", -1, 0, W, E),
)


# [Mykhailo] Coordinates are (x, y). The grid stores rows first.
# Skip cells outside the board and cells reserved for the digits.
def neighbours(point: Point, width: int, height: int,
               blocked: set[Point]) -> Iterator[Point]:
    """Yield adjacent playable coordinates in compass order."""
    x, y = point
    for _, dx, dy, _, _ in DIRECTIONS:
        other = x + dx, y + dy
        if (0 <= other[0] < width and 0 <= other[1] < height
                and other not in blocked):
            yield other


# [Mykhailo] Both cells store the shared wall. Moving east clears
# mask 2 in the left cell and mask 8 in the right cell.
def carve(grid: Grid, start: Point, end: Point) -> None:
    """Open both sides of the shared wall between adjacent cells."""
    x, y = start
    for _, dx, dy, wall, opposite in DIRECTIONS:
        if (x + dx, y + dy) == end:
            grid[y][x] &= ~wall
            grid[y + dy][x + dx] &= ~opposite
            return
    raise ValueError("A passage must join adjacent cells")


# [Mykhailo] Only nearby squares can change after opening a passage.
# A fully open 3 by 3 square has none of its 12 internal walls.
def open_square(grid: Grid, point: Point) -> bool:
    """Check all 3 by 3 windows containing point."""
    x, y = point
    for top in range(max(0, y - 2), min(y + 1, len(grid) - 2)):
        for left in range(max(0, x - 2), min(x + 1, len(grid[0]) - 2)):
            if all(
                (i == left + 2 or not grid[j][i] & E)
                and (j == top + 2 or not grid[j][i] & S)
                for j in range(top, top + 3)
                for i in range(left, left + 3)
            ):
                return True
    return False


# [Mykhailo] BFS visits cells in order of distance from the entry.
# Store the first parent and direction for each cell. Walk backwards
# from the exit and reverse the collected directions.
def shortest_path(grid: Grid, entry: Point, exit_pos: Point) -> str:
    """Return one shortest NESW route, or raise if the exit is unreachable."""
    queue = deque([entry])
    parent = {entry: (entry, "")}
    while queue:
        current = queue.popleft()
        if current == exit_pos:
            steps = []
            while current != entry:
                current, letter = parent[current]
                steps.append(letter)
            return "".join(reversed(steps))
        x, y = current
        for letter, dx, dy, wall, _ in DIRECTIONS:
            other = x + dx, y + dy
            if not grid[y][x] & wall and other not in parent:
                parent[other] = current, letter
                queue.append(other)
    raise ValueError("Exit unreachable")
