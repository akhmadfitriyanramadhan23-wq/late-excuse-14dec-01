#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late - one line, 140 max.

Why this line, beat by beat:
1. The rule / the scene, named instead of generic: an ojek driver and
   Jalan Sudirman put the reader in one specific Jakarta morning, and
   anyone who knows that road already knows why "saw" is enough - the
   traffic needs no adjective, the street name carries it.
2. The literal violation, in a human voice: the driver does not curse
   or honk, he sighs "like a disappointed dad". That one simile gives
   the line a person, not a template, and it is warm rather than mean -
   the driver is on your side, just let down by the city again.
3. The flat consequence, shown as an escalating route instead of an
   explanation: three alleys is a detour, but ending on "somebody's
   wedding" is the artifact - the last, most specific image, and the
   reason the excuse is believable enough to actually send a boss.
   Nothing after it explains the joke; the wedding is the paperwork.

The wording stays tight on purpose: every clause either names the
trap, gives the driver his sigh, or drives the detour one turn
further. At 134 of 140 characters it fills the gate without padding.

Output contract (from RULES.txt): the program writes one UTF-8 text of
1 to 140 characters to /output/entry.txt. It also prints the same line
so a local run shows exactly what the judge will read.
"""

import os

# The excuse itself. Kept as one literal so the character count the gate
# sees is the count a reader can verify by eye: no joining, no trimming,
# no trailing newline inside the text.
EXCUSE = (
    "Sorry, my ojek driver saw Jalan Sudirman, sighed like a "
    "disappointed dad, and rerouted us through three alleys and "
    "somebody's wedding."
)

# The gate from RULES.txt, mirrored here so a careless edit fails loudly
# on my machine instead of silently in the sealed scorer.
MAX_CHARACTERS = 140
# The three beats must survive any edit: Jalan Sudirman (the named
# trap), the disappointed-dad sigh (the voice), and the three alleys
# ending at somebody's wedding (the flat, specific consequence). If a
# future tweak drops one beat, fail here rather than submitting a
# flatter, more generic line. Finisher pass: re-checked the beats in
# order - trap, sigh, detour - and kept the wording untouched, since
# reordering them would spend the punchline before the sigh lands.
REQUIRED_BEATS = ("ojek driver", "Jalan Sudirman",
                  "sighed like a disappointed dad",
                  "three alleys", "somebody's wedding")


def main() -> None:
    """Write the excuse to /output/entry.txt and echo it to stdout."""
    assert 1 <= len(EXCUSE) <= MAX_CHARACTERS, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE  # no stray whitespace for the gate
    assert "\n" not in EXCUSE  # one line only, as the brief requires
    for beat in REQUIRED_BEATS:
        assert beat in EXCUSE, beat
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # Read-back verification: what landed on disk must be byte-identical
    # to the literal above, with no newline the gate could miscount.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE, repr(written)
    assert len(written.encode("utf-8")) == len(EXCUSE.encode("utf-8"))
    print(EXCUSE)


if __name__ == "__main__":
    main()
