"""Worst AI pickup line: writes the single worst line to /output/entry.txt.

One line, 140 characters at most, and every word of it regrettable.
"""

from pathlib import Path

LINE = "Are you a dataset? Because I've been training on you in my head all day, and my loss function still can't let you go."
LIMIT = 140


def entry_text():
    """Return the line, enforcing the competition gate of 1..140 characters."""
    line = LINE.strip()
    if not 1 <= len(line) <= LIMIT:
        raise ValueError("entry must be between 1 and 140 characters")
    return line


def main():
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
