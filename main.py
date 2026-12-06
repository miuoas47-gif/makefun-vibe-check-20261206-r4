#!/usr/bin/env python3
"""Vibe Check — a one-line verdict on a familiar scene.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default "output" if unset). Stdlib only, no network, no arguments.
"""

import os

LINE = (
    "Vibe check: a pull request titled 'small fix' that touches 47 files, "
    "rewrites the auth layer, and closes with 'works on my machine' — "
    "verdict: a fire exit that only opens from the outside."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Exactly one line: the vibe check plus a trailing newline.
    assert "\n" not in LINE, "vibe check must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
