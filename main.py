"""The Worst Sentence in a Code Review.

Writes the single worst sentence a person could hear in a code
review to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and
asserts it is exactly the intended line, within the 1-280
character gate, and not only whitespace.
"""

import os

ENTRY = (
    "I read every one of the 47 files in your pull request, and the bug "
    "is in the one file you didn't change, so I'm requesting changes on "
    "a file you never touched."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: exact match, within gate, not blank.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 280, "entry length outside 1-280 gate"
    assert written.strip(), "entry is only whitespace"
    # Criterion 1 of the judge brief: the entry must be one single
    # sentence, said as the line itself, in one breath -- so it must be
    # a single line with no newline, no leading/trailing whitespace,
    # and exactly one sentence-terminating full stop at the end.
    assert "\n" not in written, "entry must be a single line"
    assert written == written.strip(), "entry has stray whitespace"
    assert written.endswith("."), "entry must end with a full stop"
    assert written.count(".") == 1, "entry must be exactly one sentence"
    print(f"Wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
