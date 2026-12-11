"""Two spanning trees and the extra edges for a playable board."""

from collections.abc import Iterator
from random import Random

from .grid import Grid, Point

Graph = dict[Point, list[Point]]
Edge = tuple[Point, Point]


# [Mykhailo] DFS keeps the current branch on a stack. Backtrack
# at dead ends and open passages only to unvisited cells.
def dfs(graph: Graph, start: Point, rng: Random) -> Iterator[Edge]:
    """Yield a randomized depth-first spanning tree."""
    stack = [start]
    seen = {start}
    while stack:
        current = stack[-1]
        choices = [p for p in graph[current] if p not in seen]
        if not choices:
            stack.pop()
            continue
        other = rng.choice(choices)
        seen.add(other)
        stack.append(other)
        yield current, other


# [Mykhailo] Prim picks a random edge along the tree boundary.
# Swap it with the last edge for constant-time removal.
def prim(graph: Graph, start: Point, rng: Random) -> Iterator[Edge]:
    """Yield a spanning tree using randomized frontier edges."""
    seen = {start}
    frontier = [(start, p) for p in graph[start]]
    while frontier:
        index = rng.randrange(len(frontier))
        current, other = frontier[index]
        frontier[index] = frontier[-1]
        frontier.pop()
        if other in seen:
            continue
        seen.add(other)
        yield current, other
        frontier.extend((other, p) for p in graph[other] if p not in seen)


# [Mykhailo] Three set bits mean three walls and one exit.
def dead_end(grid: Grid, point: Point) -> bool:
    """Return whether the cell has exactly one passage."""
    x, y = point
    return grid[y][x].bit_count() == 3
