"""Three Steps, No Scrape — text entry for make.fun bounty.

Bounty: u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea
Task shape: save burnt rice in exactly three kitchen steps, within
280 characters.  The rescue logic is deliberately ordered: stop the
heat without stirring (so the scorched layer is not mixed upward),
lift only the clean top rice while leaving a safety margin above the
dark layer, then let a dry bread slice absorb the smoky aroma under
a cover before discarding it and fork-fluffing.

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "1. Off the heat now; do not stir, so the scorched bottom stays put. "
    "2. Spoon only the top fluffy rice into a warm bowl, stopping 2 cm "
    "above the dark layer. "
    "3. Lay a dry bread slice on top, cover 5 minutes, discard it, "
    "then fork-fluff."
)
MAX_CHARS = 280
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    for step in ("1. ", "2. ", "3. "):
        if step not in entry:
            raise ValueError(f"entry is missing step marker {step!r}")
    if "4. " in entry:
        raise ValueError("entry must contain exactly three steps")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
