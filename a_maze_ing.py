"""Show a maze from a configuration file and react to keys."""

from functools import partial
from pathlib import Path
from secrets import randbits
import sys

from config_parser import Config, load_config
from display import COLORS, animate, draw_maze
from mazegen import MazeGenerator
from output_writer import save_maze

MENU = "r = new, p = path, c = color, a = animate, q = quit (then Enter): "


# [Oleg + Mykhailo] Connect the generator to the existing file writer.
# Use partial to bind the display settings before passing the callback.
def new_maze(config: Config, seed: int,
             color: str | None = None) -> MazeGenerator:
    """Generate and save one board, optionally drawing live steps."""
    maze = MazeGenerator(config.width, config.height, config.entry,
                         config.exit_pos, config.perfect, seed,
                         config.algorithm)
    show = None
    if color is not None:
        show = partial(animate, entry=config.entry, exit_pos=config.exit_pos,
                       color=color)
    grid, path = maze.generate(on_step=show)
    save_maze(config.output_file, grid, config.entry, config.exit_pos, path)
    return maze


# [Oleg + Mykhailo] Keep the menu and track the current seed.
# Use r for the next seed and a to animate the current one.
def run(config: Config) -> None:
    """Draw the maze and handle commands until the user quits."""
    seed = config.seed if config.seed is not None else randbits(32)
    maze = new_maze(config, seed)
    show_path = False
    color_index = 0
    while True:
        print(f"{config.algorithm}  SEED={seed}")
        draw_maze(maze.grid, config.entry, config.exit_pos, maze.path,
                  show_path, COLORS[color_index], maze.pattern)
        choice = input(MENU).strip().lower()
        if choice == "q":
            return
        if choice == "r":
            seed += 1
            maze = new_maze(config, seed)
        elif choice == "p":
            show_path = not show_path
        elif choice == "c":
            color_index = (color_index + 1) % len(COLORS)
        elif choice == "a":
            maze = new_maze(config, seed, COLORS[color_index])


# [Oleg + Mykhailo] Check arguments and report errors.
# Protect the configuration file from being overwritten.
def main() -> None:
    """Check the arguments, load the config and start."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt", file=sys.stderr)
        sys.exit(1)
    try:
        config = load_config(sys.argv[1])
        if Path(config.output_file).resolve() == Path(sys.argv[1]).resolve():
            raise ValueError("OUTPUT_FILE would overwrite the config")
        run(config)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
