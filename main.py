"""Entry for the make.fun bounty: Your Game Character's One-Line Yelp Review of How You Play.

Writes the level-61 bard's one-star review of its player (194 of the 199
characters allowed) to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

# Persona with class and level, a habit outside the brief's example list
# (save-scumming conversations), and a role-reversal close: the bard plays
# the lute, the player plays the save file.
TEXT = "★☆☆☆☆ Level 61 bard here: he reloads every conversation until the innkeeper loves him, then wonders why nobody in town trusts him. I play the lute; he plays the save file. Would not party again."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
