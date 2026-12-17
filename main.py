"""Last Cookie Excuse: write one funny excuse line to /output/entry.txt."""

import os

LINE = (
    "I ate the last Christmas cookie so nobody had to fake "
    "'no, you take it' for twenty minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
