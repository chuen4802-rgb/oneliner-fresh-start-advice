"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to
/output/entry.txt, then reads it back and verifies the gate:
UTF-8 text, a single complete sentence, 1-120 characters,
not blank, and an exact round-trip match with the line below.

The line: before planning the new life, live one ordinary hour
in it -- make tea, sit by the window, and stay.
"""

import os

LINE = (
    "Before you plan the new life, live one ordinary hour in it: "
    "make tea, sit by the window, and stay."
)
OUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "round-trip mismatch"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the line.
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    print(f"Wrote {len(text)} characters to {OUT}")


if __name__ == "__main__":
    main()
