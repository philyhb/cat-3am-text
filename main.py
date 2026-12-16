"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes exactly one line to /output/entry.txt. Kept under 140
characters as a conservative self-check; exact character limit was
not verified on the detail page in this run.
"""

import os

ENTRY = "human wake up. i stared at the wall for six minutes and it did not feed me once. somehow this is your fault."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
