"""Stand-in for the partner's generator: always returns the test map."""

from config_parser import Config


def generate(config: Config) -> tuple[list[list[int]], str]:
    """Return the grid and the shortest path for the test map."""
    expected = (3, 2, (0, 0), (0, 1))
    given = (config.width, config.height, config.entry, config.exit_pos)
    if given != expected:
        raise ValueError("the test map needs WIDTH=3, HEIGHT=2, "
                         "ENTRY=0,0, EXIT=0,1")
    return [[13, 5, 3], [13, 5, 6]], "EESWW"
