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
A maze can have at most 250000 cells (for example 500 by 500).
