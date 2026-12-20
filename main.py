#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to /output/entry.txt.

The clock gives up on its owner: it sends Dan, who came to pick
him up, driving on without him, and awards custody of the owner
to the blanket. The betrayal is the punchline, so the line stops
right after the custody verdict with nothing explained.
"""

import os

# Intent: Dan driving on is the irreversible stake, and custody is
# the verdict -- keep both beats and no third clause explaining them.
LINE = "Fifth snooze. I told Dan to drive on; the blanket won custody of you."


def main() -> None:
    if not 1 <= len(LINE) <= 139 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-139 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
