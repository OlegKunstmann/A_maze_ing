"""Show a maze from a configuration file and react to keys."""

import sys

from config_parser import Config, load_config
from display import COLORS, animate, draw_maze
from maze_stub import generate
from output_writer import save_maze

MENU = "r = new, p = path, c = color, a = animate, q = quit (then Enter): "


def new_maze(config: Config) -> tuple[list[list[int]], str]:
    """Generate a maze and save it to the output file."""
    grid, path = generate(config)
    save_maze(config.output_file, grid, config.entry, config.exit_pos, path)
    return grid, path


def run(config: Config) -> None:
    """Draw the maze and handle commands until the user quits."""
    grid, path = new_maze(config)
    show_path = False
    color_index = 0
    while True:
        draw_maze(grid, config.entry, config.exit_pos, path, show_path,
                  COLORS[color_index])
        choice = input(MENU).strip().lower()
        if choice == "q":
            return
        if choice == "r":
            grid, path = new_maze(config)
        elif choice == "p":
            show_path = not show_path
        elif choice == "c":
            color_index = (color_index + 1) % len(COLORS)
        elif choice == "a":
            animate(grid, config.entry, config.exit_pos, COLORS[color_index])


def main() -> None:
    """Check the arguments, load the config and start."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt", file=sys.stderr)
        sys.exit(1)
    try:
        run(load_config(sys.argv[1]))
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
