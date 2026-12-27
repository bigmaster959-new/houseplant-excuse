"""Write a petty, dignified excuse from a houseplant that died on holiday."""

import os

ENTRY = (
    "I did not die of thirst; I resigned with dignity after you left me "
    "one teaspoon of water, a locked window, and a cousin who lovingly "
    "watered the plastic plant twice."
)

assert len(ENTRY) <= 200, "entry must be at most 200 characters"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
