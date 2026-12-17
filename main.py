"""Save the burnt rice: exactly three steps, no stirring, bread trick."""

from pathlib import Path

ENTRY = (
    "1. Off the heat now; do not stir, so the scorched bottom stays put. "
    "2. Spoon only the top fluffy rice into a warm bowl, stopping 2 cm "
    "above the dark layer. 3. Lay a dry bread slice on top, cover 5 "
    "minutes, discard it, then fork-fluff."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert entry.startswith("1.") and " 2. " in entry and " 3. " in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
