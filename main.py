"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Drafting notes:
- Rejected: anything about alarms or traffic. The brief explicitly
  rewards dodging those, and every entrant will try one anyway.
- Rejected: "my cat sat on my laptop." Cute, but it is the internet's
  most recycled excuse; believable, zero surprise.
- Rejected: elaborate disasters (flood, power cut). A judge asks
  "could a real person have lived this that morning?" — disasters
  fail that test and smell invented.
- Kept: the shower join. It is embarrassingly plausible — everyone
  has taken a call from a stupid place — and the image of nodding
  along, muted, at a shampoo bottle is specific enough to picture.
  The sting is that he was technically "there" the whole time.
- Length matters: the gate caps at 120 characters, so the line is
  built to land inside that without trimming the punchline.
"""

import os

# Gate: 1-120 UTF-8 characters, not only whitespace.
MAX_CHARS = 120

# Revision after a first local run: "the whole time" sharpens the sting
# (he never actually missed it) and still fits the 120-char gate.
LINE = (
    "Sorry — I joined the 9am call from the shower, muted, "
    "nodding along at a shampoo bottle the whole time."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
