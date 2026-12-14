"""A deadline excuse with the varnish stripped off.

Monday optimism, three ceremonial renames, a blizzard of tiny
questions, and a Thursday meeting that finally forced the start.
"""
from pathlib import Path

CEILING = 280
DESTINATION = Path("/output/entry.txt")
WEEK = (
    "Honestly, I opened the file Monday, renamed it 'final' three times, answered 214 'quick questions,' "
    "and only started the actual work after Thursday's meeting about why it wasn't done."
)


def audited_excuse() -> str:
    """Return the excuse after checking the gate and the joke."""
    overflow = len(WEEK) - CEILING
    if overflow > 0:
        raise ValueError(f"excuse overflows the gate by {overflow} characters")
    weekdays = [day for day in ("Monday", "Thursday") if day in WEEK]
    if len(weekdays) != 2:
        raise ValueError("both bookend weekdays must survive the edit")
    return WEEK


def headroom() -> int:
    """Characters still spare under the ceiling, for the record."""
    return CEILING - len(audited_excuse())


def deliver() -> None:
    """Write the audited excuse where the judge will find it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(audited_excuse(), encoding="utf-8")
    print(audited_excuse())


if __name__ == "__main__":
    deliver()
