"""The performance review your houseplant would file on you, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Exceeds expectations at apologising, needs improvement at watering; promoted me to the windowsill, then forgot I live there."
# - "Q1: thriving. Q2: drought. Q3: flood. Q4: a sincere speech. Overall: manages by crisis, with love."
# - "Strengths: talks to me daily. Weaknesses: waters me monthly. Recommendation: keep, but assign a backup human."
# Critique: the quarterly version is lively but reads like a diary; the strengths/weaknesses format is unmistakably a review. Revision keeps that format and adds the apologetic flood, which is the most houseplant-specific grievance.
LINE = 'Strengths: talks to me daily. Weaknesses: waters me monthly, then floods me apologetically. Recommendation: retain, but assign a backup human.'


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
