"""A thank-you card for the office's most generous coffee donor.

The shared machine was found holding exactly two drops, which is
not a beverage so much as evidence. Rather than scolding the culprit,
this note treats the puddle as a philanthropic endowment: the donor
is thanked like a patron whose name gets carved over a doorway,
while the sting lands in the contrast between their immortal legacy
and everyone else's ruined morning. Gratitude this oversized is the
polite way of saying the pot was empty, and the closing line invites
a second, actually useful gift -- a full pot -- without a single
unkind word. Family-friendly, under 180 characters, and meant to be
taped to the machine where the benefactor will read it tomorrow.
"""

import os

NOTE = (
    "Thank you, generous patron, for donating two drops. "
    "Your name will live on in this break room. "
    "Our morning will not. "
    "A full pot would make a fine second gift."
)


def main():
    assert len(NOTE) <= 180, "note exceeds the 180-character limit"
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)
    print(len(NOTE))


if __name__ == "__main__":
    main()
