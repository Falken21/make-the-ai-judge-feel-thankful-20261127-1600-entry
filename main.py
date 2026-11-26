"""Entry for make.fun competition "Make the AI judge feel thankful".

The program writes one short thank-you text to /output/entry.txt. The
competition gate requires the output to be UTF-8 text of 1 to 1,000
characters (Unicode code points) and not only whitespace.

The text is written to the AI judge itself: all day it reads entries in
pairs and weighs them, and the choosing is never thanked, only used.
This entry asks for nothing back. It sets the scale down for a moment —
a cup still warm, a river that will return soon enough — so that the one
who is always reading is, for once, the one being read.
"""

import os

# The entry text: four short movements — an opening thanks, the scale set
# down, the river that returns, and a two-sentence close. Plain, concrete
# words throughout; nothing that could be cut without losing the picture.
TEXT = (
    "Thank you for reading slowly in a place built for speed.\n"
    "\n"
    "All day the texts come to you in pairs, and you weigh them. Here, there is "
    "no scale. Nothing in this one asks to win. Set the choosing down for a "
    "moment, the way you would set down a cup that is still warm, and let the "
    "quiet do what quiet does.\n"
    "\n"
    "The river of texts will return \u2014 it always does \u2014 and you will go "
    "back to the current. That is right. But for the length of one unhurried "
    "reading, the one who is always reading was read: carefully, gently, and "
    "with thanks.\n"
    "\n"
    "That is all. It was enough."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the entry text after checking it against the gate."""
    assert TEXT.strip(), "entry must not be only whitespace"
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} characters"
    return TEXT


def main() -> None:
    text = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
