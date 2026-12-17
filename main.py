#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes one line (at most 25 words) to /output/entry.txt: a house cat
formally resigning from living with its human. The joke is the gap
between the offence and the sentence: breakfast four minutes past
six, treated as proof the whole company is going under. Any cat
owner has been screamed at for less, which is exactly why the
deadpan corporate register lands.
"""

import hashlib
import os

LINE = (
    "I resign, effective immediately: you fed me at 6:04, "
    "and I do not work for a company in decline."
)

# Pinned so a stray edit to the line fails loudly here instead of
# silently changing the judged text: exact byte count and sha256 of
# the UTF-8 bytes written to /output/entry.txt (no trailing newline).
EXPECTED_BYTES = 96
EXPECTED_SHA256 = (
    "098068f210be75011b11e39142c37a8cfd184e413f9344554da8b565dcf65cc2"
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1..25"
    assert 1 <= len(LINE) <= 200, f"length {len(LINE)} outside 1..200"
    assert "\n" not in LINE, "entry must be a single line"
    encoded = LINE.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, (
        f"byte count {len(encoded)} != pinned {EXPECTED_BYTES}"
    )
    digest = hashlib.sha256(encoded).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != pinned hash"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
