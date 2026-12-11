*This project has been created as part of the 42 curriculum by mybun, <OLEG_INTRA_LOGIN>.*

# A-Maze-ing

## Description

A terminal maze generator for subject 2.3. It builds a random maze, reserves
closed cells for the digits 42, solves it and writes the result in hexadecimal.
The default board has loops for a Pac-Man style game. Set PERFECT=True for
a tree with exactly one route between any two playable cells.

## Instructions

Use Python 3.10 or later. The program itself uses the standard library.
From this directory run `python3 a_maze_ing.py config.txt` or `make run`.
A colour terminal at least 81 columns wide fits the default board.

Type a letter and press Enter. E marks entry, X marks exit, # marks a digit
cell and dots show the route. The exit and entry stay inside the border.

| Key | Action |
| --- | --- |
| p | Toggle the shortest route |
| c | Cycle wall colours |
| r | Increment the displayed seed, generate and save the next board |
| a | Run generation again with the current seed and draw live openings |
| q | Quit |

For development, use a virtual environment. Rebuild the wheel from source
during evaluation with the same commands.

```sh
python3 -m venv .venv
. .venv/bin/activate
make install
make lint
make lint-strict
make package
python3 -m pip install --force-reinstall ./mazegen-1.0.0-py3-none-any.whl
```

`make debug` runs pdb. `make clean` removes caches and local build products.
Use `make run CONFIG=other.txt` for another file. Keep the wheel in the Git root.

## Configuration and output

Write one KEY=VALUE per line. Blank lines and lines beginning with # are
ignored. Use each key once. Coordinates start at (0,0) in the upper left.

| Key | Meaning |
| --- | --- |
| WIDTH, HEIGHT | Required positive integer dimensions |
| ENTRY, EXIT | Required distinct x,y positions inside the grid |
| OUTPUT_FILE | Required writable destination, overwritten on generation |
| PERFECT | Required True or False. The sample uses False |
| SEED | Optional integer. Omit for a fresh random starting seed |
| ALGORITHM | Optional DFS (default) or PRIM, case insensitive |

Paths are relative to the working directory. Each output row has one hex
digit per cell. A blank line separates rows from entry, exit and the NESW
solution on three lines. Every line ends with LF.

## Design and bonuses

* Iterative DFS uses a stack and tends to create winding passages. Randomized
  Prim samples frontier edges, giving a more branching alternative. Both
  add one unseen vertex per edge, so V playable cells need V-1 edges.
* In playable mode we add passages at dead ends. Each extra edge adds one
  independent cycle. We require at least two and reject any opening that
  completes a fully open 3 by 3 square. A failed attempt can restart up to
  31 times. A one-dimensional board or 2 by 2 cannot support this mode.
* Three digit sizes leave a border for circulation. The mask shifts to
  protect the endpoints and, in playable mode, a centre cell. If none fits,
  the program warns and omits the digits. The 7 by 5 compact glyph can
  enclose unavoidable tips. The supplied checker counts those separately.
  The default 20 by 15 board has zero tips, including enclosed ones.
* BFS explores by distance. Remembering the previous cell and step gives
  a shortest path even with cycles. Tree building and solving use linear
  time and storage in the number of cells per attempt. Live terminal
  animation redraws the board at each accepted step.
* With the school script available, run
  `python3 maze_analyzer.py maze.txt --max-dead-ends 0` and read the verdict.
  Check the route separately because the analyzer ignores the route line.

## Using mazegen in another project

Requires Python 3.10+. Install with
`python3 -m pip install ./mazegen-1.0.0-py3-none-any.whl`.

```python
from mazegen import MazeGenerator

maze = MazeGenerator(20, 15, entry=(0, 0), exit_pos=(19, 14),
                     perfect=False, seed=42, algorithm="PRIM")
grid, path = maze.generate()
print(grid[0][0], path)
assert grid is maze.grid and path == maze.path
```

Coordinates are (x, y), starting at the top left. Access a cell as
`grid[y][x]`. Closed walls have bits N=1, E=2, S=4 and W=8. The route
contains one NESW letter per move. The default endpoints are opposite
corners. DFS is the default algorithm. Set perfect=True for a tree.
Use an integer seed to reproduce a run in the same Python environment.

The optional `generate(on_step=callback)` calls `callback(grid, pattern)`
after each accepted opening. Treat both arguments as read-only live objects.
Copy rows to keep snapshots. A retry may restart with a fresh grid.
The set `maze.pattern` contains the closed digit coordinates. An unsuitable
size or endpoint placement can leave it empty with a warning on stderr.
Impossible parameters or unsuccessful generation raise ValueError.

## Team and project management

Oleg's starting point was the terminal, menu, parser and file writer in
[commit 5a06953](https://github.com/OlegKunstmann/A_maze_ing/tree/5a0695302435556c2f8c96e131a7e6061fb108f4).
Mykhailo's assigned scope covers generation, solving, packaging and integration.
English comments above functions identify the original part, the new part
and shared integration points. These labels describe responsibility.

The initial plan used a fixed 3 by 2 map so display work could start early.
The shared grid and route format let us reuse the writer. Integration replaced
the stub with the package and changed animation to follow real openings.
Agreeing on the animation callback earlier would have saved a second pass.
Tools include Git, Make, pip, flake8, mypy and the provided analyzer.

## Resources

* 42 A-Maze-ing subject 2.3 and the supplied maze_analyzer.py
* [Maze generation algorithms](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
* [Breadth-first search](https://en.wikipedia.org/wiki/Breadth-first_search)
* [Python deque](https://docs.python.org/3/library/collections.html#collections.deque)
* [Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
* [ANSI terminal colours](https://en.wikipedia.org/wiki/ANSI_escape_code)

AI use. The original README credits Claude Code for help writing and
explaining the display, configuration, file output and documentation.
ChatGPT generated the new generator implementation, integration, packaging,
comments and documentation, and ran automated checks. The team should review
the implementation and update this account with its own changes.
