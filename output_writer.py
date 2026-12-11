"""Save a maze in the hexadecimal output format."""

Point = tuple[int, int]


# [Oleg] Encode each cell as one hex digit. Leave a blank line
# before writing the entry, exit and shortest route.
def save_maze(filename: str, grid: list[list[int]], entry: Point,
              exit_pos: Point, path: str) -> None:
    """Write the grid, a blank line, then entry, exit and path."""
    with open(filename, "w", encoding="utf-8", newline="\n") as file:
        for row in grid:
            file.write("".join(f"{cell:X}" for cell in row) + "\n")
        file.write("\n")
        file.write(f"{entry[0]},{entry[1]}\n")
        file.write(f"{exit_pos[0]},{exit_pos[1]}\n")
        file.write(path + "\n")
