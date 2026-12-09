"""Wi-Fi Password Punchline Sprint entry: write the winning joke to the entry file."""

from pathlib import Path

PUNCHLINE = "Our Wi-Fi password's under the router: squat-based authentication."
ENTRY_PATH = Path("/output/entry.txt")
LIMIT = 140


def render() -> str:
    text = PUNCHLINE.strip()
    if not text or len(text) > LIMIT:
        raise ValueError("punchline must be 1..140 characters")
    return text


def main() -> None:
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
