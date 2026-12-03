#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes one funny line to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "My password manager just asked me to prove I'm human, which felt personal after everything we've been through."


def main() -> None:
    # Gate guard: the entry must be 1-200 characters of real text.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry fails the 1-200 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
