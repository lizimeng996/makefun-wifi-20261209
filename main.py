"""Write the winning Wi-Fi password joke to /output/entry.txt."""

import os

MAX_CHARS = 140
WINNING_LINE = "Our Wi-Fi password's under the router: squat-based authentication."


def validate_line(text):
    text = text.strip()
    if not text:
        raise ValueError("Line must not be empty.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Line must not exceed {MAX_CHARS} characters.")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(validate_line(WINNING_LINE) + "\n")


if __name__ == "__main__":
    main()

