"""One text from an empty desk mug at 3 PM, begging for a refill."""

import os

TEXT = (
    "It's 3 PM and I'm empty. You've checked your phone nine times "
    "since lunch. Check the kettle once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
