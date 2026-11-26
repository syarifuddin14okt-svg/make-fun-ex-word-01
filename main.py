#!/usr/bin/env python3
"""Describe Your Ex in One Word — make.fun entry.

Writes a single word to /output/entry.txt.
The word: "spam" — the ex as unwanted junk mail that keeps
showing up no matter how many times you delete it.
"""

WORD = "spam"


def verify_output():
    """Read the written file back and confirm it is byte-identical."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == WORD.encode("utf-8"), "output mismatch"
    print(f"verified {len(data)} bytes, byte-identical")


def main():
    text = WORD
    assert 1 <= len(text) <= 111, "entry must be 1-111 chars"
    assert text.strip(), "entry must not be whitespace-only"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert text == text.strip(), "no surrounding whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
