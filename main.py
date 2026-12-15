"""Honest-excuse entry: one line to a boss, capped at 280 characters.

The excuse admits the real reason -- the deadline was estimated by
the optimistic self who had not met the actual week -- in a way that
is slightly too honest to be safe and still recognisable to anyone
who has planned work on a Monday.
"""
from pathlib import Path

ADMISSION = "I missed the deadline because I estimated it on Monday,"
CONTRAST = "when I was still the version of me who believed in estimates,"
LESSON = "and the week has since introduced us, properly and at length."

HONEST_LINE = " ".join([ADMISSION, CONTRAST, LESSON])
CAP = 280


def check_honest_line(text: str) -> str:
    if "\n" in text:
        raise ValueError("honest excuse must stay on one line")
    if len(text) > CAP:
        raise ValueError(f"honest excuse is {len(text)} chars, cap is {CAP}")
    if "deadline" not in text or "Monday" not in text:
        raise ValueError("honest excuse lost its deadline or its Monday")
    return text


def write_honest_line(text: str) -> Path:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output destination for honest-excuse")


if __name__ == "__main__":
    print(write_honest_line(check_honest_line(HONEST_LINE)))
    print(HONEST_LINE)
