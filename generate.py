"""Contest entry for "Your Game Character's One-Line Yelp Review of How You Play".

Rule: entry.txt must be one line of English, 1-199 characters, written as a
Yelp-style review by a video game character rating the player.
"""

import os

LINE = "★☆☆☆☆ Left me nose-first against a tavern wall for six hours, returned eating soup, and told the party we had been 'grinding.'"
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 199, f"entry must be 1-199 characters, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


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
