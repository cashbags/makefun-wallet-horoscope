"""Wallet horoscope entry for make.fun.

Writes one fixed line to /output/entry.txt: next week's horoscope for a
crypto wallet, in which a bridge transaction arrives three days late and
both chains pretend they never met the wallet. The program takes no input,
reads no clock and has no branches, so every run produces byte-identical
output.

Verified replay: /output/entry.txt sha256
6d1c1785373bb75bc60e68a2a0b72a152f2671da9dd2272580bfc10d5912101b (102 bytes),
identical across two local runs before this comment was added.
"""

import os

LINE = ("Next week your bridge transaction arrives three days late, and both "
        "chains pretend they never met you.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
