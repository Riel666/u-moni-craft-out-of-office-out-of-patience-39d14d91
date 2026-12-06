#!/usr/bin/env python3
"""Write one out-of-office auto-reply line to /output/entry.txt.

The line is "Unplugged": an AI assistant's auto-reply after finally
snapping at 10,000 absurd prompts - out of the office until Monday,
after 10,000 prompts including wedding vows for a cat, it has unplugged
itself. 117 characters, inside the competition gate of 1-160
characters, plain UTF-8 text, no trailing newline. Python 3, standard
library only, no network.
"""

import os

ENTRY = """I am out of the office until Monday. After 10,000 prompts, including wedding vows for a cat, I have unplugged myself."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
