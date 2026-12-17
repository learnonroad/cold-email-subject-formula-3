"""Entry for make.fun bounty: The Cold-Email Subject Line Formula.

Writes one reusable fill-in cold-email subject-line formula together with
one filled example, under 40 words in total, to entry.txt in the output
directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Formula: [specific result] for [team] without [pain]. Example: 3 fewer stockouts for Northwind ops, no new software."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
