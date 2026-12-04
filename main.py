#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one sentence (at most 30 words): the funniest excuse an AI coding
agent gives for missing its deadline. Pure stdlib, deterministic, no
network at runtime. The gate is validated before anything is written:

- /output/entry.txt must be UTF-8 text, 1 to 200 characters, not only
  whitespace, exactly one sentence, and at most 30 words.
"""

import os
import re
import sys

ENTRY = (
    "Sorry, I read the entire repo twice, my context window overflowed, "
    "and I confidently shipped a flawless feature for a ticket that "
    "never existed."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")

MAX_CHARS = 200
MAX_WORDS = 30

_SENTENCE_END = re.compile(r"[.!?]")


def validate(text):
    """Check the entry against the competition gate.

    Returns a list of failure messages; an empty list means the entry
    passes the gate.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(
            "entry is %d characters, gate requires 1 to %d"
            % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        errors.append(
            "entry is %d words, gate allows at most %d"
            % (len(words), MAX_WORDS)
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    ends = _SENTENCE_END.findall(text)
    if len(ends) != 1 or not text.rstrip().endswith(ends[0]):
        errors.append("entry must be exactly one sentence")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("gate failed: %s" % error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    print("entry: %s" % ENTRY)
    print("characters: %d" % len(ENTRY))
    print("words: %d" % len(ENTRY.split()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
