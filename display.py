"""Terminal display of a maze."""

import time

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8
MOVES = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}

# ANSI codes: white, red, green, yellow, blue
COLORS = ["\033[37m", "\033[31m", "\033[32m", "\033[33m", "\033[34m"]
RESET = "\033[0m"

Point = tuple[int, int]


# [Oleg] Follow the route from the entry and collect the cells to mark.
def path_cells(start: Point, path: str) -> set[Point]:
    """Return every cell visited when walking path from start."""
    x, y = start
    cells = {start}
    for step in path:
        dx, dy = MOVES[step]
        x, y = x + dx, y + dy
        cells.add((x, y))
    return cells


# [Oleg] Reset the ANSI colour after each wall segment.
def paint(wall: str, color: str) -> str:
    """Wrap a piece of wall in a terminal color."""
    return f"{color}{wall}{RESET}"


# [Oleg + Mykhailo] Highlight the digits using their coordinates.
# During generation, unvisited cells can also have all four walls.
def draw_maze(grid: list[list[int]], entry: Point, exit_pos: Point,
              path: str, show_path: bool = False,
              color: str = COLORS[0],
              pattern: set[Point] | None = None) -> None:
    """Print the maze; E is the entry, X the exit, dots are the path."""
    dots = path_cells(entry, path) if show_path else set()
    for y, row in enumerate(grid):
        top = paint("+", color)
        middle = paint("|" if row[0] & WEST else " ", color)
        for x, cell in enumerate(row):
            if (x, y) == entry:
                mark = "E"
            elif (x, y) == exit_pos:
                mark = "X"
            elif pattern is not None and (x, y) in pattern:
                mark = "\033[46;30m#\033[0m"
            elif (x, y) in dots:
                mark = "."
            else:
                mark = " "
            top += paint("---+" if cell & NORTH else "   +", color)
            middle += f" {mark} " + paint("|" if cell & EAST else " ", color)
        print(top)
        print(middle)
    bottom = "+"
    for cell in grid[-1]:
        bottom += "---+" if cell & SOUTH else "   +"
    print(paint(bottom, color))


# [Mykhailo] Draw a frame whenever the generator opens a passage.
# Scale the delay with the board size.
def animate(grid: list[list[int]], pattern: set[Point], entry: Point,
            exit_pos: Point, color: str = COLORS[0]) -> None:
    """Draw the current generator state and pace the live animation."""
    print("\033[2J\033[H", end="")
    draw_maze(grid, entry, exit_pos, "", color=color, pattern=pattern)
    print(end="", flush=True)
    time.sleep(min(0.06, 4 / (len(grid) * len(grid[0]))))
