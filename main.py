"""Toddler's one-line negotiation entry.

Angle: a toddler does not argue about bedtime in the abstract. She
offers visible proof and a child's idea of a fair trade -- one eye
already closed means half asleep, so one more story is only fair.
Simple words, a run-on rhythm, and logic that is wrong in exactly
the way a small child is wrong.
"""

import os

LINE = (
    "One more story, please, I closed one eye already, see, "
    "so I'm half asleep and half is fair."
)


def main():
    # Gate: one line, 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
