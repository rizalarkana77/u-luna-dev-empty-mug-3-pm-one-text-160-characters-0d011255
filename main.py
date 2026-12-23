# SPDX-License-Identifier: MIT
"""One text from an empty desk mug at 3 PM.

The mug texts like a person would: lowercase, a timestamp, a small
greeting -- then the joke. It has been empty since the morning
standup, it is stuck on the desk all afternoon, and instead of a
generic complaint about being empty it escalates the one way a mug
can: the pen caps that live inside it are now hostages, and the
ransom is a refill by 3:15. One clean joke, told in the mug's own
voice, with the laugh in the last words: they all walk free.
"""

import os
import sys

LIMIT = 160

# The beats of the text, in the order the mug sends them.
TIMESTAMP = "3:00pm."
GREETING = "hi, it's your mug"
GRIEVANCE = "empty since standup"
HOSTAGES = "currently holding three of your pen caps hostage"
RANSOM = "refill me by 3:15 and they all walk free."


def build_text() -> str:
    """Assemble timestamp, greeting, grievance, hostages, ransom."""
    return (
        f"{TIMESTAMP} {GREETING} \u2014 {GRIEVANCE}, "
        f"{HOSTAGES}. {RANSOM}"
    )


def validate(text: str) -> str:
    """Enforce the gate: one text, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one text message only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (TIMESTAMP, GREETING, GRIEVANCE, HOSTAGES, RANSOM):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if text != text.lower():
        raise ValueError("a 3 PM mug texts in lowercase, not captions")
    if "refill me" not in text:
        raise ValueError("the mug must beg for a refill")
    if not text.endswith("they all walk free."):
        raise ValueError("the laugh must land in the last words")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
