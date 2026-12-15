"""Write the alarm clock's 5 A.M. text to /output/entry.txt.

Candidates considered:
- The sun is still buffering, but I finished loading hours ago.
- I told your bed this is a trial separation, and it is taking it beautifully.
- I have scheduled your consciousness for immediate delivery, no signature required.
- I already told the coffee maker you are a hero, so do not make liars of us both.

The coffee-maker line won: it is plainly a 5 A.M. wake-up text, the
appliance-to-appliance collusion is fresh rather than a snooze joke, the
voice is cheerful and faintly smug, and the punch lands at the end.
"""

import os

LINE = (
    "Good morning, it's 5:00 — I've already told the coffee maker "
    "you're a hero, so don't make liars of us both."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
