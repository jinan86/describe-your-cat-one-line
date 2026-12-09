#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the entrant's cat to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic:
two runs produce byte-identical output.
"""

import os
import sys

# The line carries one cat only: the exact mark (one white eyebrow), the
# observed ritual (glasses off the nightstand at 4 a.m.), and the humour
# of living with him (sleeping on my face like rent is due).

LINE = (
    "Milo, my ginger tabby with one white eyebrow, knocks my glasses off "
    "the nightstand at 4 a.m., then sleeps on my face like rent is due."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
