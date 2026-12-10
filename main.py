#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt for local testing).
"""

import os

# The gate requires 1-180 UTF-8 characters; fail loudly if the sentence
# ever stops fitting instead of submitting an invalid entry.
def validate(text):
    """Check the entry text against the competition gate before writing."""
    assert 1 <= len(text) <= 180, "sentence must be 1-180 characters"
    # No leading/trailing whitespace: it would count against the 180 and
    # the gate rejects whitespace-only entries.
    assert text == text.strip(), "sentence must not have leading/trailing whitespace"
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    return text


SENTENCE = validate(
    "AI agents will ship better everyday apps by the end of 2027 "
    "because they never tire of the boring middle \u2014 edge cases, "
    "polish, the thousandth bug fix \u2014 where humans quietly quit."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
