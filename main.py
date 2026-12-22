"""A houseplant writes its owner's performance review (<= 200 chars).

Draft candidates:
  1. Exceeds expectations in watering, needs improvement in
     remembering I exist between guest visits.
  2. Meets expectations: waters me on a panic schedule, rotates me
     toward guilt, and talks to me only when guests visit. Promotion
     denied until the fern stops filing complaints.
  3. Q3 summary: survived two vacations, one repotting, and being
     called 'the green one' for a year. Morale is photosynthesizing.
"""

import os
from pathlib import Path

# Revision: candidate 1 is a flat summary. Candidate 2 sounds like an
# actual review ("meets expectations", "promotion denied"), adds the
# panic-watering detail, and lets a second plant file complaints.
TEXT = (
    "Meets expectations: waters me on a panic schedule, rotates me "
    "toward guilt, and talks to me only when guests visit. Promotion "
    "denied until the fern stops filing complaints."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
