"""Two-Sentence Horror entry for make.fun.

Writes exactly one horror story of exactly two sentences (<=400 chars)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
Pure stdlib only.
"""

import os
import re

STORY = (
    "Every morning I find one tooth in the kitchen sink, "
    "though I live alone and still have all of mine. "
    "This morning there were two, and one of them was a baby tooth."
)


def count_sentences(text):
    """Count sentences: split on . ! ? followed by space/end, ignoring
    abbreviations is unnecessary here since the story uses no periods
    except sentence terminators."""
    parts = [p for p in re.split(r"[.!?]+", text.strip()) if p.strip()]
    return len(parts)


def validate(text):
    assert 1 <= len(text) <= 400, f"length {len(text)} out of 1..400"
    assert count_sentences(text) == 2, (
        f"expected exactly 2 sentences, got {count_sentences(text)}"
    )
    assert text.strip() == text, "no leading/trailing whitespace"
    return text


def main():
    story = validate(STORY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(story + "\n")
    print(f"wrote {path} ({len(story)} chars, "
          f"{count_sentences(story)} sentences)")


if __name__ == "__main__":
    main()
