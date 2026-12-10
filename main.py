#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest Error Message for Real Life Wins".

Writes the one-line entry to entry.txt in the output directory.
The entry is a single sentence, kept short on purpose.
"""

import os

ENTRY = "Error 418: Teapot found where your motivation should be \u2014 please refill with coffee and restart your ambitions."


def main():
    # The output directory comes from the environment, defaulting to "output".
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
