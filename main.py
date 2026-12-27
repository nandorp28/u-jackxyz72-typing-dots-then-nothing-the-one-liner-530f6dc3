#!/usr/bin/env python3
"""Write the typing-dots one-liner entry.

The line is built from its beats so the joke's structure stays visible:
the dots and their duration, the vanishing, the writer's quiet reversal,
and the one personal detail (the shower rehearsal) saved for the sting.
"""

import os
import sys

MAX_CHARS = 140

BEATS = (
    "My boss's dots blinked for 90 seconds, vanished,",
    "and I quietly un-resigned",
    "in the shower I'd rehearsed it in.",
)


def build_line() -> str:
    """Join the beats into one clean, self-contained line."""
    return " ".join(beat.strip() for beat in BEATS)


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 characters, one line."""
    if line != " ".join(line.split()):
        raise ValueError("entry must not carry stray or doubled spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")
    return line


def output_paths() -> list[str]:
    """The grader reads /output/entry.txt; locally, mirror beside main.py."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return [
        "/output/entry.txt",
        os.path.join(script_dir, "output", "entry.txt"),
    ]


def write_entry(line: str) -> list[str]:
    written = []
    for path in output_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            written.append(path)
        except OSError:
            # /output exists only inside the grader sandbox; the local
            # mirror still proves the entry when run outside it.
            continue
    if not written:
        raise OSError("could not write the entry to any output path")
    # Read every copy back: a silent partial write would fail the gate
    # only after submission, so catch it here instead.
    for path in written:
        with open(path, encoding="utf-8") as handle:
            if handle.read() != line + "\n":
                raise OSError(f"read-back mismatch at {path}")
    return written


def main() -> int:
    line = validate(build_line())
    for path in write_entry(line):
        print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
