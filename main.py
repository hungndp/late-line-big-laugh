#!/usr/bin/env python3
"""Entry program for 'Late Line, Big Laugh' (make.fun).

The whole submission is one late-for-work line: the speaker's 7:02
bus left without him, he ran six blocks after it, and the driver
stopped just to wave. One incident, one mechanism, a grounded
physical scene, and the twist lands on the last word.

The program writes that line to entry.txt inside the directory named
by MAKEFUN_OUTPUT_DIR (falling back to /output when unset), which is
where the make.fun harness looks for the artifact it scores.
"""

import os
from pathlib import Path

SETUP = (
    "Sorry I'm late, Mr. Chen — my 7:02 bus left without me, I ran "
    "six blocks after it, and the driver stopped just to "
)
PUNCH = "wave."

TEXT = SETUP + PUNCH

OUTPUT_NAME = "entry.txt"
CHAR_LIMIT = 140


def validate(line: str) -> None:
    """Refuse anything the gate would refuse: not one trimmed line."""
    if "\n" in line:
        raise ValueError("excuse must be a single line, no newline")
    if line != line.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(f"excuse must be 1-{CHAR_LIMIT} characters, got {len(line)}")


def write_line(target_dir: Path, line: str) -> Path:
    """Place `line` into target_dir/entry.txt and return the file path.

    The gate wants exactly one line of 1 to CHAR_LIMIT characters, so
    anything longer, or holding a newline, is refused here instead of
    being written.
    """
    validate(line)
    target_dir.mkdir(parents=True, exist_ok=True)
    artifact = target_dir / OUTPUT_NAME
    artifact.write_text(line, encoding="utf-8")
    return artifact


def run() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    written = write_line(destination, TEXT)
    print(f"wrote {written} ({len(TEXT)} chars): {TEXT}")


if __name__ == "__main__":
    run()
