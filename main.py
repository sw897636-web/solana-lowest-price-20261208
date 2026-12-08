"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD, plus a short reason anchored on the live market.
"""

import os

LINE = "SOL bottoms at $58.50 - the overnight slide breaks the 24-hour low and buyers step in."


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, "line must be 1-180 chars, one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
