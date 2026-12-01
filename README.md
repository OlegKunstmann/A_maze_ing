*This project has been created as part of the 42 curriculum by <login1>, <login2>.*

# A-Maze-ing

## Description

A maze generator with a terminal display. This folder holds the display and
control part: reading the config file, drawing the maze, keys for the user,
and saving the maze to a file. The maze generator itself is a separate module
and is replaced here by a stand-in (`maze_stub.py`) that returns a small test
map.

## Instructions

Needs Python 3.10 or newer.

```
python3 a_maze_ing.py config.txt
```

Type a letter, then Enter:

| Key | Action |
|-----|--------|
| `r` | generate a new maze |
| `p` | show or hide the shortest path |
| `c` | change the wall colour |
| `a` | animate the maze being revealed |
| `q` | quit |

Config file: one `KEY=VALUE` per line, `#` starts a comment.
Required keys: `WIDTH`, `HEIGHT`, `ENTRY` (x,y), `EXIT` (x,y),
`OUTPUT_FILE`, `PERFECT` (True or False). Optional: `SEED`.

The output file holds one hex digit per cell (bits: north 1, east 2,
south 4, west 8), then a blank line, the entry, the exit and the path.

## Resources

- Maze generation: https://en.wikipedia.org/wiki/Maze_generation_algorithm
- ANSI colour codes: https://en.wikipedia.org/wiki/ANSI_escape_code
- AI use: Claude Code wrote and explained the display, config reading,
  output writing and this README. The code was reviewed and tested by the
  authors.
