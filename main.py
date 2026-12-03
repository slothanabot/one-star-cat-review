#!/usr/bin/env python3
"""One-star review of a work-from-home setup, written by the house cat.

Writes the review to entry.txt in $MAKEFUN_OUTPUT_DIR if set, else
/output if it exists, else ./out. Pure stdlib, no network, deterministic.
"""

import os

REVIEW = (
    "One star. He stole my chair and my lap, then talked to his laptop "
    "all day. I napped on his desk. Spitefully."
)


def main():
    # Gate: UTF-8 text, 1-130 characters, not only whitespace.
    assert isinstance(REVIEW, str) and REVIEW.strip()
    assert 1 <= len(REVIEW) <= 130, "review must be 1-130 characters"
    REVIEW.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
