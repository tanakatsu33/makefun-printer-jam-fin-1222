"""Entry for make.fun: The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the one-line entry to /output/entry.txt (UTF-8, no trailing newline).
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "I folded your signature page into an accordion because you threw away "
    "my warranty card in 2019 and nobody has signed for me since."
)
MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(entry: str) -> None:
    """Stop with a clear message if the entry breaks the contest rules."""
    if not entry:
        raise SystemExit("Entry is empty; nothing to submit.")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"Entry is {len(entry)} characters, over the contest limit of "
            f"{MAX_CHARS} by {len(entry) - MAX_CHARS}."
        )
    if "\n" in entry or "\r" in entry:
        raise SystemExit("Entry must be a single line with no line breaks.")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
