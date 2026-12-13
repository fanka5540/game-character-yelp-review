"""Contest entry for "Your Game Character's One-Line Yelp Review of How You Play".

Rule: entry.txt must be one line of English, 1-199 characters, written as a
Yelp-style review by a video game character rating the player.
v5 angle: a hero reviews the player who spent the apocalypse deadline fishing.
"""

import os

LINE = "★★☆☆☆ I'm supposed to save the world in three days, but he's spent two of them fishing for a hat."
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
