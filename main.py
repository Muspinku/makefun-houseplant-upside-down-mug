#!/usr/bin/env python3
"""The Upside-Down Mug — a houseplant's one-sentence excuse.

Entry for the make.fun bounty "My Houseplant Died, One Sentence:
Its Funniest Excuse". The program writes exactly one sentence to
/output/entry.txt (UTF-8, single line) and also prints it, so it can
be run and checked locally with nothing but the Python standard
library.

The joke is told from the plant's side of the windowsill: it did not
simply die while its owner was away, it was left in the care of an
upside-down mug that was supposed to pass for a watering system —
and, in the plant's wounded judgement, that mug explains the whole
relationship.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry itself: one sentence, first person, from the plant.
ENTRY = (
    "I died while you were away; your “self-watering” system was an "
    "upside-down mug, which explains our entire relationship."
)

MAX_CHARS = 200
GRADER_OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the sentence ever stops obeying the brief."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if "http" in entry or "@" in entry:
        raise ValueError("entry must carry no links or account names")


def output_path() -> Path:
    """Prefer the grader's /output, fall back to a local entry.txt.

    An explicit ENTRY_OUTPUT environment variable wins over both,
    which keeps local testing and CI runs tidy.
    """
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    try:
        GRADER_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        if os.access(GRADER_OUTPUT.parent, os.W_OK):
            return GRADER_OUTPUT
    except OSError:
        pass
    return Path(__file__).resolve().parent / "entry.txt"


def write_entry(entry: str, path: Path) -> None:
    """Write the sentence as UTF-8 with exactly one trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")


def main() -> int:
    validate(ENTRY)
    target = output_path()
    write_entry(ENTRY, target)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
