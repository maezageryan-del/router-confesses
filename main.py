#!/usr/bin/env python3
"""The Router Confesses — one line, first person as the router.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: same bytes on every run, no network, no input read.
"""

import os

LINE = "I didn't drop the Wi-Fi at the climax \u2014 I was buffering my own feelings about the twist, and the loading bar was me crying."
# The em dash is part of the entry: it carries the turn from excuse to
# confession, so the line is stored with it, never normalised to a hyphen.


def main() -> None:
    # The gate wants 1-200 characters of real text: fail loudly, never write
    # a blank or over-long file.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
