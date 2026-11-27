#!/usr/bin/env python3
"""Write one original Monday-review line to /output/entry.txt."""

import os

ENTRY = "One star for my Monday: an hour on the train, a morning without Wi-Fi, and my boss presenting my weekend as his update."
# One line, 119 characters: inside the gate of 1 to 200 UTF-8 characters.

MAX_CHARS = 200


def validate(text):
    # Gate (RULES.txt): "/output/entry.txt is UTF-8 text of 1 to 200
    # characters, not only white space". Only a valid entry goes to the judge.
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    return text


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, out_dir)
    # Read back what was written and confirm it is the validated line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from validated text"


if __name__ == "__main__":
    main()
