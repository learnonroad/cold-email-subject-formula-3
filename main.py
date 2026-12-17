"""Entry for make.fun bounty: The Cold-Email Subject Line Formula.

Writes one reusable fill-in cold-email subject-line formula together with
one filled example, under 40 words in total, to entry.txt in the output
directory.
"""

import os
from pathlib import Path

SUBJECT_FORMULA = "Formula: [specific result] for [team] without [pain]. "
FILLED_EXAMPLE = "Example: 3 fewer stockouts for Northwind ops, no new software."

PARTS = (SUBJECT_FORMULA, FILLED_EXAMPLE)


def build_entry_text() -> str:
    """Assemble the subject-line entry from formula and example."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
