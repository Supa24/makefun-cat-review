"""One-Star Review, Written by the Cat — make.fun bounty entry.

Writes a single short one-star review, in the voice of a house cat, of
its owner's work-from-home setup, to entry.txt in the output directory.
"""

import os

ENTRY = "One star. He works from home yet ignores me, hogs the laptop, and calls my keyboard naps unprofessional. I pay rent in purrs."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
