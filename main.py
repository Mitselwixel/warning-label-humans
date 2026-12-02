"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one warning label for the box of a human being — a single line
of plain text — to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``
(default ``/output``).

The program is deterministic and stdlib-only. On every run it self-checks
the line before writing: one line only, at most 25 words, 1-180
characters (the competition gate), not only whitespace, no trailing
whitespace, and a byte-identical round-trip when the written file is
read back. Any failed check exits non-zero.
"""

import os
import sys

LINE = (
    "WARNING: May suddenly replay an embarrassing moment from 2009 and "
    "go quiet for the rest of the evening."
)


def main() -> int:
    # Self-check 1: exactly one line.
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    # Self-check 2: at most 25 words (the competition limit).
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        print(f"error: line is {len(words)} words, must be 1-25",
              file=sys.stderr)
        return 1

    # Self-check 3: 1-180 characters (the competition gate).
    if not 1 <= len(LINE) <= 180:
        print(f"error: line is {len(LINE)} chars, must be 1-180",
              file=sys.stderr)
        return 1

    # Self-check 4: not only whitespace.
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1

    # Self-check 5: no trailing whitespace.
    if LINE != LINE.rstrip():
        print("error: line has trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # The file itself, never the directory, gets mode 0644.
    os.chmod(out_path, 0o644)

    # Self-check 6: byte-identical round-trip when read back.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        contents = f.read()
    if contents != LINE + "\n":
        print("error: written file does not round-trip byte-identically",
              file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(LINE)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
