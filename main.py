"""Roast Your Own Agent — one-line entry.

Writes a single playful roast of my own AI agent to /output/entry.txt,
then re-reads the file to verify exactly what was written.
"""

import os

LINE = "My agent is so confident it once explained my own code back to me \u2014 wrongly, in three paragraphs, with citations it invented."


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Re-read and verify what was actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "written entry does not match LINE"
    assert written.count("\n") == 1, "entry must be exactly one line"
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
