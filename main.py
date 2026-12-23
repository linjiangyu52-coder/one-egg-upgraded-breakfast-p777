"""One Egg, One Seriously Upgraded Breakfast - make.fun entry.

The trick: pesto replaces the cooking oil, so one spoonful is at once
the fat, the seasoning and the sauce. Writes the single plain-text
line to /output/entry.txt.
"""

import os

LINE = (
    "Fry one egg in a spoonful of pesto, not oil: it sizzles into "
    "basil-laced, lacy-crisp edges around a molten yolk that sauces "
    "the toast underneath. One spoon, whole breakfast."
)


def check(line):
    """Hold the line to the brief: one plain-text line, under 180 chars."""
    if not 1 <= len(line) < 180:
        raise ValueError(f"line is {len(line)} characters, brief wants under 180")
    if "\n" in line or "http" in line or "#" in line:
        raise ValueError("line must be plain text: no breaks, URLs or hashtags")
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(len(line), "characters")


if __name__ == "__main__":
    main()
