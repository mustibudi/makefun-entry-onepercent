"""Entry program: writes the phone's last line to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Tell my charger I loved her, delete my 4,000 screenshots, and whatever "
    "you do, don't let the alarm see me like this."
)


MAX_CHARS = 160  # bounty cap: the last line stays under 160 characters


def main() -> None:
    """Write the single-line entry, refusing anything over the cap."""
    assert len(ENTRY) < MAX_CHARS and "\n" not in ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the last words are exactly one line.
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
