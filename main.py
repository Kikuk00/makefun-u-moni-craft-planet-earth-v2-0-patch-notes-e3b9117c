#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes a single original patch-note line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and self-validates it:
exactly one line, 1-180 characters, not only whitespace.
"""

import os
import sys

# The patch note: a dry changelog fix for a true, mildly annoying fact
# of life on Earth -- printers that only ever jam when it matters.
LINE = (
    "Fixed: printers no longer jam only when the document is urgent; "
    "they now jam at random, like everything else on Earth."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")

    # Validate before writing: one line, 1-180 chars, not only whitespace.
    if not LINE or LINE.strip() == "":
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > 180:
        print(
            f"error: entry line is {len(LINE)} characters, over the 180 limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Re-read and re-validate what was actually written.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    lines = written.splitlines()
    if len(lines) != 1:
        print(f"error: entry.txt has {len(lines)} lines, expected 1", file=sys.stderr)
        return 1
    if len(lines[0]) < 1 or len(lines[0]) > 180 or lines[0].strip() == "":
        print("error: written line fails the gate (length/whitespace)", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(lines[0])} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
