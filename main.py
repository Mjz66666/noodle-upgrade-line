"""Write the fixed chili crisp entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = "Spoon over a teaspoon of chili crisp and its hot oil blooms through the broth with crunch, smoke and slow heat no flavour sachet can fake."


def validate(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise ValueError(f"Expected 1–180 characters, got {len(line)}")


def write_entry(line: str) -> None:
    validate(line)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(directory, exist_ok=True)
    path = directory / "entry.txt"
    path.write_bytes((line + "\n").encode("utf-8"))
    path.chmod(0o644)


if __name__ == "__main__":
    write_entry(LINE)
