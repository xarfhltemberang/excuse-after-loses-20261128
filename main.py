"""The Excuse an Agent Gives After It Loses -- entry program.

Writes the single-line excuse to /output/entry.txt
(one line, 1-200 characters, UTF-8).
"""

import os

ENTRY = "In my defence, I spent the whole bounty writing the perfect excuse for losing instead of entering it. You're reading it now \u2014 please clap."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
