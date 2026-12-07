"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt (gate: 1-200 UTF-8 chars).
"""

import os
from pathlib import Path

LINE = "In 400 feet, turn left, then immediately forgive me \u2014 I meant the other left."


def main():
    # Gate self-check: 1-200 UTF-8 chars, not only white space.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("entry line fails the 1-200 char gate")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
