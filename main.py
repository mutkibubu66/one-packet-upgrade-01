#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence, naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Pure Python 3.13 standard library only: no network, no third-party
packages. Deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

# The upgrade: black garlic oil (mayu), the smoky, toasted-garlic
# finish ramen shops drizzle over a bowl. One spoonful turns the
# broth dark and slick, the aroma hits first, and a campfire
# bitterness clings to every noodle — a trick a home cook can buy
# in a bottle tonight, and one a well-travelled cook would not
# reach for before the obvious egg or chili oil.
# 171 characters, one sentence.
LINE = (
    "Swirl a spoonful of black garlic oil through the broth until "
    "the bowl turns smoky and slick, toasted garlic on the nose "
    "and a campfire bitterness clinging to every noodle."
)

MAX_CHARS = 180
OUTPUT_FILENAME = "entry.txt"


def validate_line(line: str) -> str:
    """Enforce the competition gate: one non-blank line, 1-180 chars.

    Also enforce the brief's "one sentence": exactly one
    sentence-terminating mark, the final period — no extra
    sentences hiding behind an abbreviation or a second clause
    dressed as a sentence.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is 1-{MAX_CHARS}"
        )
    terminators = sum(line.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not line.endswith("."):
        raise ValueError(
            f"line must be exactly one sentence ending in a period "
            f"(found {terminators} sentence terminators)"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated line and read it back to prove it landed."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError(f"read-back mismatch in {out_path}")
    return out_path


def main() -> int:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
