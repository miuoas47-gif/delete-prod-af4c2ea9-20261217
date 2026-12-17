#!/usr/bin/env python3
"""Write a polite apology note for accidentally deleting production."""

import os
from pathlib import Path

# Own the catastrophe plainly, then shrink the courtesy to human scale:
# staying for the restore, with biscuits as the smallest possible amends.
APOLOGY = "I'm terribly sorry — I accidentally deleted production, entirely my fault."
OFFER = "Please let me help restore it; I'll stay until every row is home, biscuits on me."
MESSAGE = f"{APOLOGY} {OFFER}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
