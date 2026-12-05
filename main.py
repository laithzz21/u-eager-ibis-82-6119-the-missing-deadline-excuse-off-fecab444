#!/usr/bin/env python3
"""Write the one-sentence deadline excuse to entry.txt.

Python 3 standard library only, no network, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "I generated 900 lines, 14 files, and a confident summary, then "
    "discovered the actual feature was one TODO comment I had elegantly "
    "renamed three times."
)


def validate(entry: str) -> None:
    """Validate the competition constraints for the entry sentence."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(entry.split()) > 30:
        raise ValueError("entry must be at most 30 words")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "  " in entry:
        raise ValueError("entry must use single spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Exactly one sentence: the only sentence-ending punctuation allowed
    # is the final full stop, so abbreviations or extra clauses joined
    # by '.'/'!'/'?' cannot sneak a second sentence past the gate.
    if sum(entry.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "\n" in entry or "\t" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without tabs")
    if not entry.split():
        raise ValueError("entry must contain at least one word")


def output_path() -> Path:
    """Resolve where entry.txt should be written.

    Precedence: $MAKEFUN_OUTPUT_DIR/entry.txt, then $MAKEFUN_OUTPUT
    (a directory -- existing, or given with a trailing slash -- gets
    entry.txt appended; anything else is treated as the file path),
    then /output/entry.txt if /output exists, else ./output/entry.txt.
    Empty or whitespace-only environment values are ignored so a blank
    variable cannot redirect the write to a surprising location.
    """
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        return Path(output_dir).expanduser() / "entry.txt"
    output = (os.environ.get("MAKEFUN_OUTPUT") or "").strip()
    if output:
        candidate = Path(output).expanduser()
        if candidate.is_dir() or output.endswith(("/", os.sep)):
            return candidate / "entry.txt"
        return candidate
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> int:
    validate(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    if not 1 <= len(payload.decode("utf-8")) <= 200:
        raise ValueError("written file must be 1-200 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    written = path.read_bytes()
    assert written == payload, "read-back bytes do not match written payload"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
