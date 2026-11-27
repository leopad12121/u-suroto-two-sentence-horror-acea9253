"""Two-sentence horror entry for make.fun's Two-Sentence Horror bounty.

Writes the entry (exactly two sentences) to entry.txt.
Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "My dog has barked at the same corner of the nursery every night since we brought the baby home. Tonight he fell silent, and the baby started barking."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
