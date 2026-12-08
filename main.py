#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt: turn the
daily check-in into a visible streak flame that matures into a rarer badge
every seven consecutive days, so a skipped day visibly costs progress and
protecting the flame pulls the user back tomorrow.

The output is fully deterministic: the same sentence, byte for byte, on
every run. No network, no randomness, no arguments.
"""

import os
import sys

SENTENCE = (
    "Turn each daily check-in into a visible streak flame that grows into a "
    "rarer badge every 7 consecutive days, so skipping a day visibly burns "
    "progress and coming back to protect the flame pulls users in tomorrow."
)

LIMIT = 240


def pick_output_dir():
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = " ".join(SENTENCE.split())
    if not text or len(text) > LIMIT or "\n" in text:
        print("error: sentence must be one line of 1-%d chars, got %d"
              % (LIMIT, len(text)), file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print("wrote %d chars to %s" % (len(text), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
