"""Last Cookie Excuse entry.

Three candidate lines were weighed before choosing the submitted one:

1. Denial as euphemism:
   "I didn't eat the last Christmas cookie; I placed it in witness
   protection, and my stomach was the safe house."
   Clear excuse and an original image, but the joke needs a beat to
   unpack "safe house" before it lands.

2. Absurd hostage logic:
   "I had to eat the last Christmas cookie because it was holding the
   glass of milk hostage, and negotiations had completely failed."
   The milk makes the Christmas-table scene instantly visual, the
   excuse is unmistakable, and "negotiations had failed" is a clean
   final turn. Strongest first-read laugh of the three.

3. Inheritance logic:
   "The last Christmas cookie left no will, so I inherited it and ate
   the estate before anyone could contest it."
   Original and neatly constructed, but it leans on legal wordplay
   and reads cleverer than it is funny.

Candidate 2 wins: it sticks closest to an actual excuse, avoids the
stock Santa/reindeer/diet angles, and its punchline arrives last.
"""

import os


# Trimmed from the draft above: "had to", "glass of", and "completely"
# were spare weight delaying the punchline, so the final line drops
# them and lets "negotiations had failed" land sooner and harder.
ENTRY = (
    "I ate the last Christmas cookie because it was holding the milk "
    "hostage and negotiations had failed."
)


def output_path():
    """Return the grader path when /output exists, else a local path.

    The grader owns /output itself, so this program only ever writes
    the file inside it; it never creates, removes, or chmods that
    directory. Locally it falls back to output/entry.txt beside this
    script so the entry can be tested without the grader mount.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be between 1 and 120 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
