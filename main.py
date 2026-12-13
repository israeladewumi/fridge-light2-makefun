"""Challenger entry: the fridge light as witness, not just narrator.

Bounty brief: one funny line of at most 160 characters spoken by
the fridge light at 3 a.m. while somebody stands at the open door
eating a specific leftover. The line must name the leftover
concretely, give the excuse made in the moment, name who gets
blamed at breakfast, and turn on its last clause.

This challenger replaces a standing line whose turn ("the dog
would never") never used the light's own watching. Here the
light itself is the turn: it flickers twice and files a witness
statement, quietly blackmailing the eater. The leftover is
Maya's last cold lasagna, the excuse whispered mid-bite is
"food safety", and her boyfriend takes the blame at breakfast.

Swap gate (fridgelight-gate-1305-dec13.md): challenger beat the
standing entry on a dev rubric (23.0 vs 19.5 of 25) and on a
held-out rubric with different weighting (22.5 vs 16.5 of 25).

Weakest leg: the excuse is terse; its implied "before it
expires" is left unsaid, and Maya's boyfriend needs a small
relationship inference from the reader.

The program is deterministic and standard-library only. It
validates the pinned line, writes it exactly (no trailing
newline) to /output/entry.txt, and reads it back to verify.
"""

import sys
from pathlib import Path

ENTRY = (
    "Fridge light, 3 a.m.: you ate Maya's last cold lasagna, "
    "whispering 'food safety,' blaming her boyfriend at "
    "breakfast; I flickered twice: statement filed."
)

OUTPUT_PATH = Path("/output/entry.txt")
PINNED_LENGTH = 153
MAX_LENGTH = 160

# Brief elements, in the order they must appear in the line.
REQUIRED_FRAGMENTS = (
    "Fridge light, 3 a.m.:",
    "Maya's last cold lasagna,",
    "'food safety,'",
    "blaming her boyfriend at breakfast;",
    "I flickered twice: statement filed.",
)


def validate(text):
    """Return the entry as ASCII bytes if every rule holds."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be 1 to 160 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length does not match the pinned line")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    turn = text.rsplit(";", 1)[-1].strip()
    if not turn.startswith("I flickered"):
        raise ValueError("last clause must turn on the light itself")
    try:
        encoded = text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    cursor = -1
    for fragment in REQUIRED_FRAGMENTS:
        found = text.find(fragment)
        if found < 0:
            raise ValueError("missing required fragment: " + fragment)
        if found <= cursor:
            raise ValueError("fragments out of order: " + fragment)
        cursor = found
    return encoded


def main():
    """Write the validated line and verify it byte for byte."""
    payload = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    read_back = OUTPUT_PATH.read_bytes()
    if read_back != payload:
        raise RuntimeError("read-back does not match the pinned entry")
    if read_back.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not the pinned length")
    if read_back.decode("ascii") != ENTRY:
        raise RuntimeError("read-back text is not the pinned entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
