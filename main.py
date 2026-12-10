"""One line, one whole story.

Writes a single-line tiny story to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line must be a whole story: a character, a turn, and an ending that lands.
"""

import os

STORY = (
    "The lighthouse keeper's daughter lit the lamp herself for the first time, "
    "and the last ship guided home was her father's."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"story is {len(text)} chars, gate is 1-240"
    assert "\n" not in text, "story must be a single line"
    assert text, "story must not be only white space"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
