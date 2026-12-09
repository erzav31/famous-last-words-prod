#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production.
"""

import os

ENTRY = (
    "I skipped the rollback plan because my code has never failed me "
    "in the 6 minutes since I wrote it \u2014 deploying to 40,000 users now."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
