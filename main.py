#!/usr/bin/env python3
"""Write the forgotten-password one-line excuse to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is inside the 140-character gate and carries one believable personal
detail: a cat named Biscuit and the year of a house move.
"""
import os

LINE = (
    "Third lockout, and my hint just says 'our cat Biscuit, the year we "
    "moved, plus enthusiasm.' Was enthusiasm one ! or three?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
