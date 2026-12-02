#!/usr/bin/env python3
"""Last Words at One Percent — the last line a phone battery says at 1%.

The program writes exactly one line of plain text to entry.txt in the
output directory the harness provides (MAKEFUN_OUTPUT_DIR, default /output).
The line must be 1-200 UTF-8 characters, a single line, nothing else.
"""

import os
import sys

# The battery's last words, written fresh for this competition.
# One line, no trailing newline: the gate reads the file as-is and the
# judge compares the exact text, so what is written is the whole entry.
LINE = "I waited six hours at 1% for you to find a charger. You found memes instead. Goodbye."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text.encode("utf-8")) <= 200):
        print(f"entry too long: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
