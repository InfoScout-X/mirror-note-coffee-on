"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Yesterday's haircut survived; today doesn't stand a chance.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Revised: ends on warmth ('Coffee's on, gorgeous'), not just the jab.
"""

import os

TEXT = "You survived yesterday with that haircut. Today doesn't stand a chance. Coffee's on, gorgeous."


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
