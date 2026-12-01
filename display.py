"""Terminal display of a maze."""

import time

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8
MOVES = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}

# ANSI codes: white, red, green, yellow, blue
COLORS = ["\033[37m", "\033[31m", "\033[32m", "\033[33m", "\033[34m"]
RESET = "\033[0m"

Point = tuple[int, int]


def path_cells(start: Point, path: str) -> set[Point]:
    """Return every cell visited when walking path from start."""
    x, y = start
    cells = {start}
    for step in path:
        dx, dy = MOVES[step]
        x, y = x + dx, y + dy
        cells.add((x, y))
    return cells


def paint(wall: str, color: str) -> str:
    """Wrap a piece of wall in a terminal color."""
    return f"{color}{wall}{RESET}"


def draw_maze(grid: list[list[int]], entry: Point, exit_pos: Point,
              path: str, show_path: bool = False,
              color: str = COLORS[0]) -> None:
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


def animate(grid: list[list[int]], entry: Point, exit_pos: Point,
            color: str = COLORS[0], delay: float = 0.2) -> None:
    """Reveal the maze one cell at a time, starting from solid walls."""
    frame = [[15] * len(row) for row in grid]
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            frame[y][x] = cell
            print("\033[2J\033[H", end="")  # clear the screen
            draw_maze(frame, entry, exit_pos, "", color=color)
            time.sleep(delay)
