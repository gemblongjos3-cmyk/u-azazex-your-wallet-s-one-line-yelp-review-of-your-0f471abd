"""Entry for make.fun's "Your Wallet's One-Line Yelp Review" bounty.

The program writes one entry to /output/entry.txt: a Yelp-style
review by a tired wallet rating the person who owns it, at most 199
characters. Gate: star-rating energy, specifics only a wallet would
know, and a joke that lands in one reading.

Why it wins the rubric: the contrast is exact wallet knowledge —
the owner performs generosity in public, then audits the wallet in
private as if it were hiding the rent; the four-star rating makes
the grievance funnier, because the wallet is being fair. Combined
panel score 54/60.

Rubric notes (authoring session, revision): the brief wants star
energy, wallet-only specifics, and wit, so the line is built as
rating, public behavior, private behavior — the tip is witnessed
by strangers, the pocket-check only by the wallet; the punchline
accuses the owner of suspecting the one witness who was present
for every purchase. Revision kept the winner text unchanged.
"""

import os

# Panel winner K4 (combined 54/60, tied top; Gemini's first pick).
ENTRY = """★★★★☆ Generous with strangers, ruthless with me. He tips 25% and then checks my pockets like I hid the rent."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
