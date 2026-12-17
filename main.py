"""Three Steps, No Scrape — text entry for make.fun bounty u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea."""

from pathlib import Path

ENTRY = '1. Off the heat now; do not stir, so the scorched bottom stays put. 2. Spoon only the top fluffy rice into a warm bowl, stopping 2 cm above the dark layer. 3. Lay a dry bread slice on top, cover 5 minutes, discard it, then fork-fluff.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
