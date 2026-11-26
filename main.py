"""Name the Robot Band — make.fun entry.

A program that writes one funny name for a band made of robots, plus a
few words on its hit song, to /output/entry.txt (1-200 characters).

The band: The Roombas — a gang of robot vacuums. Their hit single
"Suck It Up" is a dust-eating anthem about the sock one of them
swallowed under the couch. The joke lands twice: the band name is a
household robot, and the song title is both a vacuum's job description
and a pep talk.
"""

import os

ENTRY = (
    "The Roombas \u2014 hit single 'Suck It Up': "
    "a dust-eating anthem about the sock it swallowed under your couch."
)


def main() -> None:
    # The gate only accepts 1-200 characters of non-blank UTF-8 text;
    # refuse to write anything that would fail it instead of shipping it.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-200 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
