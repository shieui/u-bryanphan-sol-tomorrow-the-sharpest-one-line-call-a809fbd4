"""SOL Tomorrow: The Sharpest One-Line Call entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow plus the single catalyst behind it.
Pure standard library, no network, no external binaries, deterministic.
"""

import os

LINE = (
    "Tomorrow SOL closes at $65.20, as the dip-buyers who defended $59 "
    "keep bidding the bounce toward $63.27, squeezing late shorts out of "
    "the way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
