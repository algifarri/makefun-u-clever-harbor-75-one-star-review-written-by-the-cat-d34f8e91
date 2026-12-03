#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Deterministic, stdlib-only entry for make.fun bounty
u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review is a single fixed string: no randomness, no network, no
input files. It is written exactly as-is, with no trailing newline,
so the graded file holds exactly the review below.

Why this review: it opens with the sharp one-star verdict, then stacks
three lived-in feline grievances — the lap permanently lost to video
calls ("in a meeting"), the keyboard getting petted more than the cat,
and lunch served late — and lands the joke on the cat escalating the
complaint to the highest authority it knows: the sunbeam.
The review is 124 characters and 24 words, inside the gate of
1-130 characters and roughly 20 words.
"""

import os

ENTRY = (
    "One star. His lap is 'in a meeting,' the keyboard gets more "
    "pets than me, and lunch was late. The sunbeam has been informed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 130, f"entry is {len(text)} chars, must be 1-130"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters, {len(text.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
