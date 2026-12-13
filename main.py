"""Contest entry for "Your Game Character's One-Line Yelp Review of How You Play".

Rule: entry.txt must be one line of English, 1-199 characters, written as a
Yelp-style review by a video game character rating the player.
v3 angle: the kingdom's last hope reviews the player who named him Sir Fartsalot.
"""

import os

LINE = "★★☆☆☆ He named the kingdom's last hope 'Sir Fartsalot,' then acted betrayed when the ancient prophecy sounded stupid."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 199, f"entry must be 1-199 characters, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"
assert set(LINE[:5]) <= {"★", "☆"} and "★" in LINE[:5], "entry must open with a star rating"


def write_entry():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
