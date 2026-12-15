"""Technically True: The Late Excuse Open - one line for make.fun.

The claim can really be true: a recurring meeting link opens last
week's room, so the speaker was genuinely present - seven days late.
"""

LINE = (
    "Sorry I'm late: the link worked first try, so I sat in last "
    "week's meeting nodding at nobody for 20 minutes — technically "
    "present, 7 days late."
)


import os
from pathlib import Path

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    line.encode("utf-8")  # gate requires UTF-8 text
    if "\n" in line or not 1 <= len(line) <= 180 or not line.strip():
        raise ValueError("entry must be one line of 1 to 180 characters")
    # Hypothesis beats: genuine late excuse, defensibly true claim
    # (recurring link opens last week's room), one visual scene, and
    # the status-reversal punch in the final clause.
    for needle in ("Sorry I'm late", "last week's meeting",
                   "nodding at nobody", "technically present, 7 days late."):
        if needle not in line:
            raise ValueError(f"missing story beat: {needle}")
    return line


def write_entry(line: str) -> None:
    os.umask(0o022)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(line) + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)


def main() -> None:
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
