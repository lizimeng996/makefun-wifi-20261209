"""Emit our chosen Wi-Fi joke line to a plain text file."""

from pathlib import Path

ENTRY = "Our Wi-Fi password's under the router: squat-based authentication."
MAX_ENTRY_LENGTH = 140


def get_entry():
    if len(ENTRY) > MAX_ENTRY_LENGTH:
        raise ValueError("Entry runs too long for the allowed limit.")
    return ENTRY


if __name__ == "__main__":
    target = Path("/output") / "entry.txt"
    target.write_text(get_entry() + "\n", encoding="utf-8")
