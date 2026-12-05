"""Sell a Comb to a Bald Man in One Line — entry program.

Writes one sales pitch, a single line, to /output/entry.txt.
The pitch sells something absurd to the person who needs it least —
a telescope to a mole — played dead straight, with the laugh in the
last few words.
"""

import os

ENTRY = "One telescope, $29, for the mole in your garden: he has spent his whole life underground, and tonight he can finally see the stars he has been digging toward."


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One line only, and a real offer names the thing and a price.
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if "$" not in text:
        raise ValueError("entry must name a price")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
