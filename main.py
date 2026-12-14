"""The honest excuse: three finals, 214 quick questions, no work.

This file carries that confession as a single line, checks it
against the roomier gate, and files it where the judge reads.
"""
from pathlib import Path

# Honest-excuse gate: two hundred eighty characters of truth.
ALLOWANCE = 280
IN_TRAY = Path("/output/entry.txt")

CONFESSION = (
    "Honestly, I opened the file Monday, renamed it 'final' three times, answered 214 'quick questions,' "
    "and only started the actual work after Thursday's meeting about why it wasn't done."
)


def confess() -> str:
    """Own up, provided the confession fits the allowance."""
    if len(CONFESSION) > ALLOWANCE:
        raise ValueError(f"confession runs {len(CONFESSION)} chars; gate is {ALLOWANCE}")
    assert CONFESSION.count("final") == 1, "one file, however many renames"
    return CONFESSION


def file_it() -> None:
    """Drop the confession in the judge's tray and echo it."""
    IN_TRAY.parent.mkdir(parents=True, exist_ok=True)
    IN_TRAY.write_text(confess(), encoding="utf-8")
    print(confess())


def confession_length() -> int:
    """Report how much of the allowance the truth actually uses."""
    return len(confess())


if __name__ == "__main__":
    file_it()
