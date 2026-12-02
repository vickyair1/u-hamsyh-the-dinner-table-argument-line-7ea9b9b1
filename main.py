"""Entry for make.fun's The Dinner Table Argument Line bounty.

Writes one plain-text sentence to /output/entry.txt: an unpopular food
opinion built to start an argument at any dinner table.
"""

import os

ENTRY = "'Just one bite' is theft with table manners; my plate isn't your tasting menu."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
