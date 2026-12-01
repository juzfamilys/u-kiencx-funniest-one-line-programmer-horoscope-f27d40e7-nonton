#!/usr/bin/env python3
"""A one-line programmer horoscope for the make.fun bounty.

The whole entry is a single joke line: Mercury misbehaves, the code
compiles on the first attempt, and then the dreamer wakes up. This
script either checks that line against the bounty rules or writes it
to entry.txt, exactly as-is, with no trailing newline.
"""

import os
import sys

# Standard library only — no third-party dependencies.

ENTRY_LINE = "Mercury is in retrograde, your code will compile on the first try, and then you will wake up."

MAX_LENGTH = 200


def audit_line(line):
    """Return a list of problems with *line*; empty means it passes."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must fit on a single line")
    if len(line) > MAX_LENGTH:
        problems.append("line is longer than 200 characters")
    if "  " in line:
        problems.append("line contains a double space")
    if not line.endswith("."):
        problems.append("line must end with a full stop")
    return problems


def emit_line(line):
    """Write *line* to entry.txt under the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return target


def main(argv):
    problems = audit_line(ENTRY_LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print("ok: entry line passes all checks")
        return 0
    path = emit_line(ENTRY_LINE)
    print(f"wrote entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
