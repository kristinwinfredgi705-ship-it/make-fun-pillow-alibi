"""The Pillow's Alibi: One Funny Line entry.

Writes one funny English line, spoken by a pillow defending itself
for making its owner late, to /output/entry.txt. The gate requires
UTF-8 text of 1 to 160 characters, not only white space.
"""

import os

# The joke works in three beats: the pillow opens like a defendant
# in court ("Your Honor, I'm feathers, not his staff"), the evidence
# lands on the owner (he drooled through three snoozes on its face),
# and the punchline recasts the pillow as an accomplice in a crime
# it could not physically commit -- the getaway driver. One line, no
# padding, and the pillow's grudge is unmistakable from the first words.
LINE = (
    "Your Honor, I'm feathers, not his staff: he drooled through "
    "three snoozes on my face — and I'm the getaway driver?"
)

MAX_CHARS = 160


def validate(line):
    """Return the line if it satisfies the gate and the brief."""
    if not line.strip():
        raise ValueError("line is only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run without a writable /output: write beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
