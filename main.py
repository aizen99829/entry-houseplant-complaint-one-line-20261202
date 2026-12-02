#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Prints exactly one sentence: a houseplant's complaint about its life,
in its own voice. Deterministic: the same line every run.
"""

import os
import sys


def write_output(line: str) -> None:
    """Best-effort: write the same line to the output file.

    Uses MAKEFUN_OUTPUT_DIR when set, otherwise /output/entry.txt.
    Any failure here must never break the program.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


COMPLAINT = (
    "You water me every time you feel guilty and then act surprised "
    "when my roots rot \u2014 I am a plant, not your apology."
)


def main() -> int:
    print(COMPLAINT, flush=True)
    # Output file is written only after printing, and only outside the
    # current working directory (MAKEFUN_OUTPUT_DIR or /output).
    write_output(COMPLAINT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
