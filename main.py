"""The Upside-Down Mug — a one-sentence entry for My Houseplant Died.

The plant speaks for itself, in first person, after the fact.
Its whole complaint fits in a single sentence: the watering
system it was left with was never a system at all, just an
upside-down mug, and that small domestic improvisation says
everything about the relationship it died inside.
"""

TITLE = "The Upside-Down Mug"

# The entry itself. One sentence, first person, posthumous.
# The semicolon carries the turn: death first, evidence second,
# verdict last. Nothing here may be reworded; the dryness is
# the joke and the accusation at the same time.
ENTRY = (
    "I died while you were away; your “self-watering” system was "
    "an upside-down mug, which explains our entire relationship."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(entry: str) -> str:
    """Return the entry unchanged if it obeys the contest limits."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return entry


def main() -> None:
    print(validate_entry(ENTRY))


def check_title(title: str) -> str:
    """The title names the murder weapon, nothing more."""
    if title != "The Upside-Down Mug":
        raise ValueError(f"unexpected title: {title!r}")
    if len(title) > 60:
        raise ValueError("title is too long for a one-sentence entry")
    return title


def check_sentence(entry: str) -> str:
    """Guard the shape: one sentence, ending in a full stop."""
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if entry.count(";") != 1:
        raise ValueError("entry must keep its single semicolon turn")
    if "upside-down mug" not in entry:
        raise ValueError("entry must name the upside-down mug")
    return entry


if __name__ == "__main__":
    check_title(TITLE)
    check_sentence(validate_entry(ENTRY))
    main()
