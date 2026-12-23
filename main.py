"""Your Fridge Writes Your Dating Profile.

One-line comedy entry: the refrigerator, which has seen the wilted
spinach bought in a burst of self-improvement, the single egg kept
like a promise, and the mystery Tupperware nobody will claim, writes
its human's dating profile with the honesty only an appliance that
has watched every 2 AM raid can manage.
"""

import os

LINE = (
    "Swipe right: he buys spinach like he'll change, keeps one lonely "
    "egg like it's commitment, and the mystery Tupperware in back has "
    "outlasted all his relationships — something here commits."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
