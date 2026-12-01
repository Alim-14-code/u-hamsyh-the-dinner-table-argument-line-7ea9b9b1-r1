"""The Dinner Table Argument Line — R1 entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. Gate: 1-180 UTF-8 characters, single sentence.
"""

import os

ENTRY = (
    # The argument: soup-as-dinner is the host's con, not a course.
    "Soup is not a meal, it's a warm drink with delusions of grandeur, "
    "and serving it as dinner is a hostage situation."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
