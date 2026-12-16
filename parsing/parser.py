"""Configuration file parser and validator for A_Maze_ing"""
from dataclasses import dataclass


class ConfigError(Exception):
    """Raised an error when config file is missing, invalid, unsage."""

