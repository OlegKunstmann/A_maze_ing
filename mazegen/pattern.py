"""Place the closed cells that form the digits 42."""

from .grid import Point

# The taller digits leave room for loops between strokes.
WIDE = (
    "#..#.###",
    "#..#...#",
    "#..#...#",
    "####.###",
    "...#.#..",
    "...#.#..",
    "...#.###",
)
LARGE = (
    "#...###",
    "#.....#",
    "#.....#",
    "###.###",
    "..#.#..",
    "..#.#..",
    "..#.###",
)
SMALL = (
    "#...###",
    "#.....#",
    "###.###",
    "..#.#..",
    "..#.###",
)


# [Mykhailo] Try the centre first. Shift the digits to keep a border
# and both endpoints free. Playable boards also need an open centre.
def place_pattern(width: int, height: int, entry: Point,
                  exit_pos: Point, perfect: bool) -> set[Point]:
    """Choose a fitting mask, preferring room for loops around the digits."""
    centres = {(x, y) for x in ((width - 1) // 2, width // 2)
               for y in ((height - 1) // 2, height // 2)}
    for font in (WIDE, LARGE, SMALL):
        spare_x = width - len(font[0])
        spare_y = height - len(font)
        pixels = [(x, y) for y, row in enumerate(font)
                  for x, char in enumerate(row) if char == "#"]
        for top in centred(spare_y):
            for left in centred(spare_x):
                mask = {(x + left, y + top) for x, y in pixels}
                if entry in mask or exit_pos in mask:
                    continue
                if perfect or centres - mask:
                    return mask
    return set()


# [Mykhailo] Try offsets in order of distance from the centre.
def centred(space: int) -> list[int]:
    """Order legal offsets by distance from the middle."""
    return sorted(range(1, space), key=lambda n: abs(2 * n - space))
