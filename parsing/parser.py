"""Configuration file parser and validator for A_Maze_ing"""
from pathlib import Path
from typing import Any


def load_config(filename: str) -> dict[str, Any]:
    config: dict[str, Any] = {}

    with Path(filename).open("r", encoding="utf-8") as file:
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
                raise ValueError(f"Line {line_number}: duplicate key {key}")

            config[key] = value

    # Минимальная конвертация типов для запуска генератора:
    config["WIDTH"] = int(config["WIDTH"])
    config["HEIGHT"] = int(config["HEIGHT"])
    ex, ey = config["ENTRY"].split(",")
    config["ENTRY"] = (int(ex), int(ey))
    xx, xy = config["EXIT"].split(",")
    config["EXIT"] = (int(xx), int(xy))
    config["PERFECT"] = config["PERFECT"].lower() == "true"
    config["SEED"] = int(config["SEED"]) if "SEED" in config else None

    return config
