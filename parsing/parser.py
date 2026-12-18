"""Configuration file parser and validator for A_Maze_ing"""
from dataclasses import dataclass
from abc import ABC, abstractmethod

class ConfigError(Exception):
    """Raised an error when config file is missing, invalid, unsage."""


@dataclass(frozen=True)
class MazeConfig:
    width: int
    height: int
    entry: tuple[int, int]
    exit_pos: tuple[int, int]
    output_file: str
    perfect: bool = False
    seed: int | None = None