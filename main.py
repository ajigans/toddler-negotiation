"""One line from a toddler negotiating at bedtime, written to /output/entry.txt."""

import os

LINE = (
    "Okay deal: three peas for three stories, "
    "and my pillow doesn't need to know."
)


def checked_line():
    """Return the entry line after checking the gate's rules locally."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 120:
        raise ValueError("the entry must fit the 120-character cap")
    return line


def main():
    line = checked_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
