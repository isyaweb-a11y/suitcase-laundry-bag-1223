"""One line from a suitcase after the trip.

The field is full of damp swimsuits and suitcases left by the door, so
this one speaks from inside instead: the laundry bag that was bought
to separate dirty from clean, never used, still folded on top of the
very socks it was meant to contain. Only the suitcase knows that
arrangement, which is exactly the grievance.
"""

import os

LINE = (
    "You bought a laundry bag so your dirty socks wouldn't touch "
    "your clean shirts. It's still folded. On top of the socks. "
    "Inside me."
)


def main() -> None:
    # Gate: UTF-8, a single line, 1-160 characters.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError(f"line must be 1-160 chars on one line, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
