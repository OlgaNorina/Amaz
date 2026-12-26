import csv
import os
import subprocess
import tempfile
from pathlib import Path
import pytest

from a_maze_ing import run_maze
from mazegen import MazeError
from parsing.parser import load_config

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "test_config.csv"
ANALYZER_CMD = ["python3", str(BASE_DIR / "maze_analyzer.py")]


def load_test_cases() -> list[dict[str, str]]:
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.mark.parametrize("row", load_test_cases(), ids=lambda r: r["name"])
def test_maze_cases(row: dict[str, str]) -> None:
    maze_out = f"output_{row['name']}.txt"
    expected = (row.get("expected") or "valid").strip().lower()

    if row.get("raw_config"):
        config_content = row["raw_config"].replace("\\n", "\n")
    else:
        config_content = (
            f"WIDTH={row['width']}\n"
            f"HEIGHT={row['height']}\n"
            f"ENTRY={row['entry']}\n"
            f"EXIT={row['exit']}\n"
            f"OUTPUT_FILE={maze_out}\n"
            f"PERFECT={row['perfect']}\n"
            f"SEED={row['seed']}\n"
        )

    with tempfile.NamedTemporaryFile(
        "w", delete=False, suffix=".txt"
    ) as tmp_cfg:
        tmp_cfg.write(config_content)
        cfg_path = tmp_cfg.name

    try:
        if expected == "invalid":
            with pytest.raises((ValueError, KeyError, MazeError)):
                config = load_config(cfg_path)
                run_maze(config)
        else:
            config = load_config(cfg_path)
            run_maze(config)

            assert os.path.exists(maze_out)
            with open(maze_out, "r", encoding="utf-8") as f:
                assert f.read().endswith("\n"), (
                    "Output file must end with a newline"
                )

            ana_res = subprocess.run(
                [*ANALYZER_CMD, maze_out],
                capture_output=True,
                text=True,
            )
            assert ana_res.returncode == 0, (
                f"Analyzer error:\n{ana_res.stderr}"
            )

            assert "Not Pac-Man-ready" not in ana_res.stdout, (
                f"Failed check:\n{ana_res.stdout}"
            )

    finally:
        for file_to_clean in (cfg_path, maze_out, "out.txt"):
            if os.path.exists(file_to_clean):
                os.remove(file_to_clean)
