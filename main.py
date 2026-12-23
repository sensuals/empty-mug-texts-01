"""One text from an empty desk mug at 3 PM, begging for a refill."""

import os

TEXT = (
    "3 PM, empty. You've looked inside me three times since lunch. "
    "Refill me; coffee doesn't grow in there."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
