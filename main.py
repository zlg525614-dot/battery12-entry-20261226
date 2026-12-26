"""Battery at 12 percent excuse entry: write the final line to disk."""

import os

ENTRY = "Sorry I couldn't help move your couch; my phone hit 12%, so I needed both hands to hold the charger at that exact 37-degree angle."
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
