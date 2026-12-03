#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes -- entry program.

Writes a single patch-note line to /output/entry.txt.

The gate for this bounty: /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space. The program validates the
line against that gate before writing it, so a bad line fails loudly
here instead of silently failing the gate in the sandbox.

The line itself is a fixed, hand-written patch note: a weather fix
that finally ships, in a straight changelog voice. It is deterministic
on purpose -- the two grading runs must produce the same text.
"""

import os
import sys
from pathlib import Path

# The patch note. One line, straight engineer's face, specific
# surprise: rain finally falls where it is wanted, instead of where
# it is most annoying.
PATCH_NOTE = (
    "Fixed: rain now falls on the plants that asked for it, "
    "not on freshly washed cars, outdoor weddings, "
    "or the day you left the windows down."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(note: str) -> str:
    """Check the note against the competition gate.

    Returns the note unchanged when it passes; raises ValueError
    with a plain explanation when it does not.
    """
    if not isinstance(note, str):
        raise ValueError("patch note must be text")
    if len(note) < MIN_CHARS:
        raise ValueError("patch note is empty")
    if len(note) > MAX_CHARS:
        raise ValueError(
            f"patch note is {len(note)} characters, over the {MAX_CHARS} limit"
        )
    if not note.strip():
        raise ValueError("patch note is only white space")
    if "\n" in note or "\r" in note:
        raise ValueError("patch note must be a single line")
    note.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return note


def output_path() -> Path:
    """Where the entry text goes.

    The harness grades /output/entry.txt. An override env var exists
    only so the entry can be tested locally without root; it is never
    set in the grading sandbox.
    """
    override = os.environ.get("PLANET_PATCH_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    try:
        note = validate(PATCH_NOTE)
    except ValueError as exc:
        print(f"error: invalid patch note: {exc}", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(note, encoding="utf-8")
    # Read-back check: the graded artifact is the file on disk, so
    # confirm what landed is exactly the validated line.
    written = target.read_text(encoding="utf-8")
    if written != note:
        print("error: entry.txt on disk differs from the validated note",
              file=sys.stderr)
        return 1
    validate(written)
    print(f"wrote {len(note)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
