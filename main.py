"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line (at most 120 characters) to /output/entry.txt:
an excuse for eating the last Christmas cookie.
"""

import os

LINE = (
    "Santa's doctor put him on a diet, so I ate the last cookie — "
    "someone had to take one for the team."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run where /output is not writable: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
