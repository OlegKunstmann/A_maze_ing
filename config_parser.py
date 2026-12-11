"""Read and check the maze configuration file."""

from dataclasses import dataclass

REQUIRED_KEYS = ("WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT")


# [Oleg + Mykhailo] Extend the settings with a choice of DFS or Prim.
@dataclass
class Config:
    """Checked settings for one maze."""

    width: int
    height: int
    entry: tuple[int, int]
    exit_pos: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None
    algorithm: str = "DFS"


# [Oleg] Split each setting at the first equals sign.
def read_pairs(path: str) -> dict[str, str]:
    """Return the KEY=VALUE lines of the file as a dictionary."""
    pairs: dict[str, str] = {}
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, separator, value = line.partition("=")
            if not separator:
                raise ValueError(f"line {number}: expected KEY=VALUE")
            pairs[key.strip()] = value.strip()
    for key in REQUIRED_KEYS:
        if key not in pairs:
            raise ValueError(f"missing key: {key}")
    return pairs


# [Oleg] Include the key in the error if conversion fails.
def to_int(key: str, value: str) -> int:
    """Turn a value into a whole number."""
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{key} must be a number, got '{value}'") from None


# [Oleg] Split x,y at the comma and check both numbers.
def to_point(key: str, value: str) -> tuple[int, int]:
    """Turn 'x,y' into a pair of numbers."""
    parts = value.split(",")
    if len(parts) != 2:
        raise ValueError(f"{key} must be x,y, got '{value}'")
    return to_int(key, parts[0]), to_int(key, parts[1])


# [Oleg] Compare strings explicitly because bool("False") is True.
def to_bool(key: str, value: str) -> bool:
    """Turn 'True' or 'False' into a boolean."""
    if value not in ("True", "False"):
        raise ValueError(f"{key} must be True or False, got '{value}'")
    return value == "True"


# [Oleg + Mykhailo] Read ALGORITHM alongside the original settings.
def load_config(path: str) -> Config:
    """Read the file and check every value."""
    pairs = read_pairs(path)
    config = Config(
        width=to_int("WIDTH", pairs["WIDTH"]),
        height=to_int("HEIGHT", pairs["HEIGHT"]),
        entry=to_point("ENTRY", pairs["ENTRY"]),
        exit_pos=to_point("EXIT", pairs["EXIT"]),
        output_file=pairs["OUTPUT_FILE"],
        perfect=to_bool("PERFECT", pairs["PERFECT"]),
        seed=to_int("SEED", pairs["SEED"]) if "SEED" in pairs else None,
        algorithm=pairs.get("ALGORITHM", "DFS").upper(),
    )
    if config.width < 1 or config.height < 1:
        raise ValueError("WIDTH and HEIGHT must be at least 1")
    for key, (x, y) in (("ENTRY", config.entry), ("EXIT", config.exit_pos)):
        if not (0 <= x < config.width and 0 <= y < config.height):
            raise ValueError(f"{key} is outside the maze")
    if config.entry == config.exit_pos:
        raise ValueError("ENTRY and EXIT must be different")
    if not config.output_file:
        raise ValueError("OUTPUT_FILE is empty")
    return config
