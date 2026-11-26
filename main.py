#!/usr/bin/env python3
"""One-Liner Laugh Lab -- entry program.

Writes one short funny line answering the prompt
"the excuse a robot vacuum gives after eating a sock"
to /output/entry.txt.

The gate requires UTF-8 text of 1 to 200 characters, not only
whitespace, so the line is kept short, single-line and plain text.
"""

import os
import sys

# The excuse: a robot vacuum doing performance-review speak. It does not
# deny eating the sock -- it reframes the sock as a qualified candidate.
# Deadpan, literal, and in-character: the job description only ever said
# "pick up small items", and the sock met every requirement.
LINE = "Per my job description: 'pick up small items.' The sock qualified."

MAX_CHARS = 200


def resolve_output_path() -> str:
    """Where to write the entry.

    The grader runs this program in a sandbox where /output is mounted,
    so the default is /output/entry.txt. ENTRY_OUTPUT overrides it for
    local testing only.
    """
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) != len(line.strip()):
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    out_path = resolve_output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {out_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
