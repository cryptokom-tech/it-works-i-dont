"""Last Words at One Percent: writes the battery's final line to entry.txt."""

import os

LINE = "1%. You'll press the power button next. It works. I don't."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "gate: 1-200 characters"
    assert written.strip(), "gate: not whitespace-only"


if __name__ == "__main__":
    main()
