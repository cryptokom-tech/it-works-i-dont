"""Last Words at One Percent: writes the battery's final line to entry.txt.

The line is judged as a dying phone battery's last words to its owner:
it must sound like a farewell at 1%, land a laugh, and feel painfully
true. The chosen line predicts the owner's next reflex (pressing the
power button) and turns on the contrast between the button and the
battery, so it is kept byte-for-byte stable across runs.
"""

import os

LINE = "1%. You'll press the power button next. It works. I don't."


def check_gate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(text) <= 200, "gate: 1-200 characters"
    assert text.strip(), "gate: not whitespace-only"
    assert "\n" not in text, "gate: one line only"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    check_gate(written)


if __name__ == "__main__":
    main()
