"""Empty Mug Texts Luna entry.

Writes one short text, in the voice of an empty desk mug at 3 PM
begging its drinker for a refill, to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 160 characters.
"""

import os

ENTRY_TEXT = (
    "3 PM, empty. You've looked inside me three times since lunch. "
    "Refill me; coffee doesn't grow in there."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 160, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
