#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt. Bare invocation, no arguments, no input needed,
fully deterministic.
The line is 122 characters, inside the 1-140 gate, one line,
no trailing newline.
"""

import os

LINE = "My phone died at 1% while Maps was mid-sentence, so I turned left into a stranger's driveway and waved like I lived there."


def main():
    # Gate self-check: the sealed scorer only accepts 1-140 chars,
    # one line, not only whitespace. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify what landed: re-read and confirm the file holds exactly
    # the gated line, so a partial write can never ship silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry.txt does not match LINE"


if __name__ == "__main__":
    main()
