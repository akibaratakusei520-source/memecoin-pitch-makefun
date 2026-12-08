#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes a single-sentence pitch for an invented memecoin to /output/entry.txt.
"""

import os

LINE = (
    "RENTDUE ($RENT): the memecoin that pumps on the 1st of every month, "
    "because no force in finance is stronger than a landlord who will "
    "not negotiate."
)


def main() -> None:
    # The gate requires 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
