"""Configuration file parser and validator for A_Maze_ing"""
from pathlib import Path
from typing import Any
from mazegen.exceptions import MazeError

KEYS = {"WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"}


def load_config(filename: str) -> dict[str, Any]:
    path = Path(filename)
    if not path.is_file():
        raise MazeError(f"Configuration file not found: '{filename}'")

    config: dict[str, Any] = {}

    try:
        with path.open("r", encoding="utf-8") as file:
            for line_number, raw_line in enumerate(file, start=1):
                line = raw_line.strip()

                if not line or line.startswith("#"):
                    continue

                if "=" not in line:
                    raise ValueError(f"Line {line_number}: expected KEY=VALUE")

                key, value = (part.strip() for part in line.split("=", 1))
                if not key:
                    raise ValueError(f"Line {line_number}: empty key")
                if key in config:
                    raise ValueError(
                        f"Line {line_number}: duplicate key {key}"
                    )

                config[key] = value
    except OSError as err:
        raise MazeError(f"Failed to read config file '{filename}': {err}")

    missing_key = KEYS - config.keys()
    if missing_key:
        raise MazeError(
            f"Missing required keys: {', '.join(sorted(missing_key))}"
        )

    try:
        config["WIDTH"] = int(config["WIDTH"])
        config["HEIGHT"] = int(config["HEIGHT"])
        config["SEED"] = int(config["SEED"]) if "SEED" in config else None
    except ValueError as err:
        raise MazeError("WIDTH, HEIGHT and SEED must be integers") from err

    for key in ("ENTRY", "EXIT"):
        coords = config[key].split(",")
        if len(coords) != 2:
            raise MazeError(
                f"{key} must be in 'x,y' format, got '{config[key]}'"
            )
        try:
            config[key] = (int(coords[0]), int(coords[1]))
        except ValueError as err:
            raise MazeError(f"{key} coordinates must be integers") from err

    is_perfect = config["PERFECT"].lower()
    if is_perfect not in ("true", "false"):
        raise MazeError(
            f"PERFECT must be True or False, got '{config['PERFECT']}'"
        )

    config["PERFECT"] = is_perfect == "true"

    return config
