"""Restart Required to Update: The Honest One-Line Popup.

Candidates drafted:
1. Restart now or in 10 minutes? Both buttons mean yes; the countdown just
   lets you watch your unsaved work realise it was never the priority.
2. Your update moves one button 4 pixels left, so naturally everything you
   have not saved since Tuesday must die for it.
3. We fixed a bug you will never see by creating one you will never forget:
   losing the form you just filled in twice.
4. I could have restarted at 3 a.m. while you slept, but where is the drama?
   Click Restart; your 40 tabs have had a good run.
5. Update ready. Save your work, close your 40 tabs, and say goodbye to the
   one tab playing music you can never find.
6. Restart required: I waited for your 47 tabs, unsaved deck, and one perfect
   sentence to align, because this update cannot wait another minute.
"""

import os

# Winner: candidate 6, sharpened — the trivial payoff (a rounder icon)
# against the maximally loaded moment is the sting the brief asks for.
ENTRY = (
    "Restart required: I waited for your 47 tabs, unsaved deck, and one "
    "perfect sentence to align, because this update — a slightly rounder "
    "Settings icon — simply cannot wait."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
