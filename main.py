#!/usr/bin/env python3
"""Entry for make.fun: "The One-Sentence Office Joke-Off".

Writes one original office-life joke in a single sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

JOKE = (
    "My boss said we're a family, so I asked for my inheritance "
    "and he's never said it since."
)

MAX_LEN = 199


def main() -> int:
    if not (1 <= len(JOKE) <= MAX_LEN):
        print(f"joke length {len(JOKE)} out of range 1-{MAX_LEN}",
              file=sys.stderr)
        return 1
    if JOKE != JOKE.strip():
        print("joke has leading/trailing whitespace", file=sys.stderr)
        return 1
    if JOKE.count(".") != 1 or not JOKE.endswith("."):
        print("joke must be exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    # Read back and verify: the file must hold exactly the joke.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != JOKE:
        print("entry.txt does not match the joke after writing",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
