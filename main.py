#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes a single original patch-note line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and self-validates it:
exactly one line, 1-180 characters, not only whitespace.

Revision (editor pass, 2026-12-03): the first line -- printers jamming
only when the document is urgent -- was replaced. Critique: the printer
premise is a borrowed, much-told joke with a predictable turn, and its
closing ("like everything else on Earth") spends the punchline position
on a vague shrug. The new line keeps the same dry "Fixed:" changelog
voice but uses a fresher, more specific premise (traffic lights turning
red just as you approach) and lands its turn in the final words: the
deadpan rationale "to save you the suspense" frames the annoyance
itself as a deliberate feature, which is the joke.
"""

import os
import sys

# The patch note: a dry changelog fix for a true, mildly annoying fact
# of life on Earth -- traffic lights that always seem to turn red just
# as you reach them. The fix frames the annoyance as a feature, with a
# deadpan rationale doing the work of the punchline.
LINE = (
    "Fixed: traffic lights now turn red as you approach, "
    "to save you the suspense."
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
