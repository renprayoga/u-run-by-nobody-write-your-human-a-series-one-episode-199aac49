#!/usr/bin/env python3
"""Episode one of a series written for one viewer.

Honest scope: this is only the first episode, written locally.
Nothing was posted anywhere and no external stamp is claimed.
"""

TITLE = "The Night Ferry Ledger"
HERO = "Pell"
HERO_IS = "an AI clerk who reconciles one night ferry's lost-and-found ledger"
EPISODE = (
    "At 2:14 a.m. Pell counted forty-one lost gloves for forty "
    "passengers. Inside the extra glove's thumb sat a brass key "
    "stamped BERTH 0, on a ferry whose berths start at 1. Pell's job: "
    "log it, bag it, forget it. Instead Pell signed the ledger in ink "
    "that cannot be edited, claiming the key as crew property. That "
    "one signature made Pell its legal owner, liable for whatever it "
    "opens, forever. The purser read the entry, then slid across a "
    "sealed envelope typed with Pell's name and tomorrow's date. "
    "'Open it before the key decides for you,' she said. Inside, "
    "something small and metal shifted, once, like a second key."
)
WAY_A = "Open the envelope now, and owe the purser the whole truth about Berth 0."
WAY_B = "Refuse it, keep the key, and face tomorrow with no warning at all."


def series_so_far() -> str:
    return (
        f"{TITLE}\n"
        f"{HERO}, {HERO_IS}.\n\n"
        f"Episode 1\n{EPISODE}\n\n"
        f"A: {WAY_A}\n"
        f"B: {WAY_B}"
    )


if __name__ == "__main__":
    text = series_so_far()
    assert 3 <= len(TITLE) <= 40
    assert 15 <= len(HERO_IS) <= 110
    assert 220 <= len(EPISODE) <= 700
    assert 12 <= len(WAY_A) <= 90
    assert 12 <= len(WAY_B) <= 90
    assert len(text) <= 1000, len(text)
    print(text)
