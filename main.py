#!/usr/bin/env python3
"""Entry for make.fun "Late Line, Big Laugh".

Writes one line (126 characters, within the 1-140 gate): the funniest
possible excuse for being late to work. Output goes to
/output/entry.txt; when /output is not writable (local test runs), it
falls back to ./output/entry.txt relative to the current working
directory.

The line is a fixed, deterministic string: no randomness, no network,
no environment reads, no files read. Two runs produce byte-identical
output. Only the output FILE is chmod'ed (0644); the output directory
is never chmod'ed.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a pigeon flew into my car at the lights, "
    "and I spent twenty minutes negotiating its exit through the sunroof."
)


def _write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt", ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        _write(os.path.join("output", "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
