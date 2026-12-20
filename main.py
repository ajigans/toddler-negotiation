"""One line from a toddler negotiating at bedtime, written to /output/entry.txt."""

import os

LINE = (
    "Okay deal: three peas for three stories, "
    "and my pillow doesn't need to know."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 120, "the entry must fit the 120-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
